#!/usr/bin/env python3
"""Verifica i link realmente prodotti dal sito. Default: primo/ultimo per formato."""
import argparse
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from dati_corsi import leggi_corsi, url_lezione


def piano(corsi, tutti=False):
    controlli, mancanti = [], []
    for c in corsi:
        for formato, col in [('avi', 5), ('pdf', 6)]:
            if formato == 'avi' and not c['video']:
                continue
            presenti = []
            for r in c['lezioni']:
                d = r['dati']
                if len(d) > col and d[col] == 'm':
                    mancanti.append((c['file'], d[0], formato))
                else:
                    presenti.append((c['file'], d[0], formato, url_lezione(c, d, formato)))
            if presenti:
                controlli.extend(presenti if tutti else ([presenti[0]] if len(presenti)==1 else [presenti[0], presenti[-1]]))
    return list(dict.fromkeys(controlli)), mancanti


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--tutte', action='store_true', help='controlla tutti i link, non solo gli estremi')
    p.add_argument('--corso', action='append', help='sigla JS, ripetibile')
    p.add_argument('--dry-run', action='store_true', help='mostra URL senza rete')
    p.add_argument('--report', type=Path, default=Path.home()/'Downloads'/'report-link-lezioni.txt')
    args = p.parse_args()
    corsi = leggi_corsi()
    if args.corso:
        selezione = set(args.corso)
        corsi = [c for c in corsi if Path(c['file']).stem in selezione]
        if {Path(c['file']).stem for c in corsi} != selezione:
            p.error('corso non trovato')
    controlli, mancanti = piano(corsi, args.tutte)
    if not controlli:
        p.error('nessun link da verificare')
    print(f'Corsi: {len(corsi)}; link: {len(controlli)}; assenze dichiarate nelle colonne visibili: {len(mancanti)}')
    errori = 0
    report = []
    for i, (corso, numero, formato, url) in enumerate(controlli, 1):
        if args.dry_run:
            print(url)
            continue
        try:
            req = Request(url, headers={'User-Agent':'HomePage2026-link-checker/3.0', 'Range':'bytes=0-0'})
            with urlopen(req, timeout=30) as resp:
                stato = resp.status
                tipo = resp.headers.get('Content-Type','').lower()
                letto = resp.read(1)
                ok = stato in (200,206) and bool(letto) and 'text/html' not in tipo
                dettaglio = f'{stato} {tipo}'
        except (HTTPError, URLError, OSError) as exc:
            ok, dettaglio = False, str(exc)
        errori += not ok
        riga = f'[{i}/{len(controlli)}] {"OK" if ok else "ERRORE"} {corso} L{numero} {formato} {dettaglio} {url}'
        report.append(riga)
        print(riga)
    if args.dry_run:
        return 0
    report += ['', f'Validi: {len(controlli)-errori}; errori: {errori}', '', 'Assenze dichiarate:', *[f'{c} L{n} {f}' for c,n,f in mancanti]]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text('\n'.join(report)+'\n', encoding='utf-8')
    print(f'Errori: {errori}; report: {args.report}')
    return int(bool(errori))

if __name__ == '__main__':
    raise SystemExit(main())
