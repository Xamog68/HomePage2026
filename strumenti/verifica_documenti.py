#!/usr/bin/env python3

from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from dati_corsi import leggi_corsi

controlli = []
for corso in leggi_corsi():
    for documento in corso['documenti']:
        nome = documento['file']
        archivio = corso['archivio']
        url = corso['base'] + archivio + '/Documenti/' + quote(nome, safe='/')
        controlli.append((corso['file'], archivio, nome, url))

ok = 0
errori = 0
sospetti = 0
righe_report = []

print(f"Collegamenti da controllare: {len(controlli)}")
print()

for numero, (js, archivio, nome, url) in enumerate(controlli, 1):
    sospetto = "/" in nome or ".." in nome

    richiesta = Request(
        url,
        headers={"User-Agent": "HomePage2026-link-checker/3.0", "Range": "bytes=0-0"},
        method="GET",
    )

    try:
        with urlopen(richiesta, timeout=30) as risposta:
            stato = risposta.status
            tipo = risposta.headers.get("Content-Type", "").lower()
            letto = risposta.read(1)

        valido = stato in (200, 206) and bool(letto) and "text/html" not in tipo

    except HTTPError as exc:
        stato = exc.code
        valido = False

    except URLError as exc:
        stato = f"RETE: {exc.reason}"
        valido = False

    except Exception as exc:
        stato = repr(exc)
        valido = False

    if valido:
        esito = "OK"
        ok += 1
    else:
        esito = "ERRORE"
        errori += 1

    if sospetto:
        etichetta = " SOSPETTO"
        sospetti += 1
    else:
        etichetta = ""

    print(
        f"[{numero:3}/{len(controlli)}] "
        f"{esito:6} {str(stato):>4}{etichetta}  "
        f"{js}: {nome}"
    )

    righe_report.append(
        "\n".join([
            f"{esito}{etichetta}",
            f"JS:       {js}",
            f"Archivio: {archivio or '(storico HP_AD)'}",
            f"File:     {nome}",
            f"URL:      {url}",
            f"HTTP:     {stato}",
            "",
        ])
    )

report = Path.home() / "Downloads" / "report-link-documenti.txt"
report.parent.mkdir(parents=True, exist_ok=True)
report.write_text(
    "\n".join([
        "REPORT DEI COLLEGAMENTI AI DOCUMENTI",
        "====================================",
        "",
        f"Collegamenti controllati: {len(controlli)}",
        f"Validi:                   {ok}",
        f"Errori:                   {errori}",
        f"Percorsi sospetti:        {sospetti}",
        "",
        *righe_report,
    ]),
    encoding="utf-8",
)

print()
print(f"Validi:            {ok}")
print(f"Errori:            {errori}")
print(f"Percorsi sospetti: {sospetti}")
print(f"Report salvato in {report}")
raise SystemExit(int(bool(errori or sospetti)))
