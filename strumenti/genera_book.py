#!/usr/bin/env python3
"""Genera il sorgente TeX del book dai dati attivi del corso; non compila."""
import argparse
from pathlib import Path
import re
from dati_corsi import leggi_corsi, ROOT


def testo(s):
    # Solo testo: niente matematica o virgolette tipografiche LaTeX.
    s = str(s).replace('"', "'").replace('→', ' verso ').replace('->', 'verso')
    s = s.replace('–', '--').replace('—', '---')
    sost = {'#': r'\#', '%': r'\%', '&': r'\&', '_': r'\_', '$': r'\$',
             '{': r'\{', '}': r'\}', '\\': r'\textbackslash{}',
             '~': r'\textasciitilde{}', '^': r'\textasciicircum{}',
             '<': r'\texorpdfstring{\textless}{<}', '>': r'\texorpdfstring{\textgreater}{>}' }
    return ''.join(sost.get(c,c) for c in s)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('corso', help='sigla JS, per esempio PCM_26')
    p.add_argument('--nome', required=True)
    p.add_argument('--anno', required=True)
    p.add_argument('--etichetta-anno', default='A.A.')
    p.add_argument('--volume', default='')
    p.add_argument('--inizio', type=int, required=True)
    p.add_argument('--fine', type=int, required=True)
    p.add_argument('--output', type=Path, required=True, help='file .tex nella cartella TeX accanto a Pdf')
    p.add_argument('--spazio-indice', default='2ex')
    p.add_argument('--force', action='store_true', help='consente di sostituire un sorgente esistente')
    a = p.parse_args()
    c = next((c for c in leggi_corsi() if Path(c['file']).stem == a.corso), None)
    if c is None: p.error('corso non trovato')
    if a.inizio < 1 or a.fine < a.inizio: p.error('intervallo non valido')
    if not re.fullmatch(r'\d+(?:\.\d+)?(?:ex|em|pt)', a.spazio_indice): p.error('spazio indice non valido')
    if not re.fullmatch(r'[A-Za-z0-9_-]+', c['prefisso']): p.error('prefisso file non standard')
    if a.output.suffix != '.tex' or a.output.parent.name != 'TeX': p.error('output richiesto in TeX/*.tex')
    if a.output.exists() and not a.force: p.error('sorgente esistente; usare un altro nome o --force')
    righe = {r['indice']:r['dati'] for r in c['lezioni']}
    argomenti, inclusioni = [], []
    for i in range(a.inizio, a.fine+1):
        d = righe.get(i)
        if d is None or (len(d)>6 and d[6]=='m'): p.error(f'lezione {i} o PDF assente; gestire manualmente')
        n = str(d[0]).zfill(c['cifre'])
        if not n.isdigit(): p.error(f'numero lezione non standard: {n}')
        pdf = a.output.parent.parent/'Pdf'/f"{c['prefisso']}{n}.pdf"
        if not pdf.is_file(): p.error(f'PDF non trovato: {pdf}')
        argomenti.append(r'\expandafter\def\csname argomento'+str(i)+r'\endcsname{'+testo(d[4])+'}')
        inclusioni.append(r'\AggiungiFile{'+n+r'}{\csname argomento'+str(i)+r'\endcsname}{'+str(i)+'}')
    volume = testo(a.volume)
    valori = {'NOME':testo(a.nome), 'ANNO':testo(a.anno), 'ETICHETTA':testo(a.etichetta_anno),
              'PREFISSO':c['prefisso'], 'SPAZIO':a.spazio_indice,
              'VOLUME_TITOLO':r'\medskip\\{\Large \textbf{('+volume+')}}' if volume else '',
              'VOLUME_HEADER':' ('+volume+')' if volume else '',
              'ARGOMENTI':'\n'.join(argomenti), 'INCLUSIONI':'\n'.join(inclusioni)}
    modello = (ROOT/'strumenti/modelli/book.tex.in').read_text(encoding='utf-8')
    risultato = re.sub(r'@@([A-Z_]+)@@', lambda m: valori[m[1]], modello)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    with a.output.open('w' if a.force else 'x', encoding='utf-8') as f: f.write(risultato)
    print(f'{a.output}: {len(inclusioni)} lezioni; compilare due volte con pdfLaTeX')

if __name__ == '__main__': main()
