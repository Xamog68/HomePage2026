#!/usr/bin/env python3
"""
Genera un inventario dei corsi descritti nei file js/corsi/*.js.

Uso:
    python3 strumenti/genera-inventario.py

Output:
    documentazione/INVENTARIO-CORSI.md

I dati attivi sono letti con Node.js attraverso dati_corsi.py.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from dati_corsi import leggi_corsi


RADICE = Path(__file__).resolve().parents[1]
CARTELLA_CORSI = RADICE / "js" / "corsi"
FILE_OUTPUT = RADICE / "documentazione" / "INVENTARIO-CORSI.md"
FILE_INDICI = RADICE / "documentazione" / "indici-book.csv"


@dataclass
class Corso:
    file: str
    nome: str
    lezioni: int
    video_mancanti: list[str]
    pdf_mancanti: list[str]
    books: list[tuple[str, str]]
    indici_books: dict[str, str]


def valore_mancante(
    lezione: list,
    posizione: int,
) -> bool:
    """
    Controlla se una certa posizione della lezione contiene
    il marcatore `m`.
    """
    if len(lezione) <= posizione:
        return False

    return (
        str(lezione[posizione])
        .strip()
        .lower()
        == "m"
    )



def leggi_indici_books(percorso: Path) -> dict[str, str]:
    """
    Legge il CSV prodotto da verifica-indici-book.py.

    Restituisce un dizionario:
        nome_file_pdf -> si / no / dubbio / errore
    """
    if not percorso.is_file():
        return {}

    risultati = {}

    with percorso.open(
        "r",
        encoding="utf-8",
        newline="",
    ) as file_csv:
        lettore = csv.DictReader(file_csv)

        for riga in lettore:
            nome_file = (riga.get("file") or "").strip()
            stato = (
                riga.get("indice_cliccabile")
                or ""
            ).strip().lower()

            if nome_file:
                risultati[nome_file] = stato

    return risultati

def elenco_o_trattino(valori: list[str]) -> str:
    """
    Restituisce un elenco separato da virgole oppure un trattino.
    """
    return ", ".join(valori) if valori else "—"


def descrivi_books(
    books: list[tuple[str, str]],
) -> str:
    """
    Produce il testo Markdown della colonna relativa ai book.
    """
    if not books:
        return "—"

    risultati = []

    for titolo, file_pdf in books:
        if titolo and file_pdf:
            risultati.append(
                f"`{file_pdf}` ({titolo})"
            )

        elif file_pdf:
            risultati.append(
                f"`{file_pdf}`"
            )

        else:
            risultati.append(
                titolo or "book senza nome"
            )

    return "<br>".join(risultati)


def descrivi_indici(
    books: list[tuple[str, str]],
    indici_books: dict[str, str],
) -> str:
    """
    Riassume lo stato degli indici cliccabili dei book del corso.

    Restituisce:
    - ``—`` se il corso non ha book;
    - ``sì`` se tutti i book hanno l'indice cliccabile;
    - ``no`` se nessun book lo ha;
    - ``parziale (n/totale)`` se soltanto alcuni lo hanno;
    - ``da verificare`` se mancano dati;
    - ``dubbio`` o ``errore`` nei rispettivi casi.
    """
    if not books:
        return "—"

    stati = []

    for _titolo, file_pdf in books:
        nome_file = Path(file_pdf).name

        if not nome_file:
            stati.append("da verificare")
            continue

        stato = indici_books.get(nome_file, "")
        stati.append(stato or "da verificare")

    if all(stato == "si" for stato in stati):
        return "sì"

    if all(stato == "no" for stato in stati):
        return "no"

    if "errore" in stati:
        return "errore"

    if "dubbio" in stati:
        return "dubbio"

    verificati = [
        stato
        for stato in stati
        if stato in {"si", "no"}
    ]

    if len(verificati) != len(stati):
        return "da verificare"

    cliccabili = sum(stato == "si" for stato in stati)

    return f"parziale ({cliccabili}/{len(stati)})"


def genera_markdown(corsi: list[Corso]) -> str:
    """
    Genera il contenuto del file Markdown finale.
    """
    righe = [
        "# Inventario dei corsi",
        "",
        "<!-- File generato automaticamente da strumenti/genera-inventario.py -->",
        "",
        (
            "| File JS | Corso | Lezioni | Video mancanti | "
            "PDF mancanti | Book | Indice cliccabile |"
        ),
        "|---|---|---:|---|---|---|---|",
    ]

    for corso in corsi:
        righe.append(
            "| "
            + " | ".join(
                [
                    f"`{corso.file}`",
                    corso.nome.replace("|", r"\|"),
                    str(corso.lezioni),
                    elenco_o_trattino(
                        corso.video_mancanti
                    ),
                    elenco_o_trattino(
                        corso.pdf_mancanti
                    ),
                    descrivi_books(
                        corso.books
                    ).replace("|", r"\|"),
                    descrivi_indici(
                        corso.books,
                        corso.indici_books,
                    ).replace("|", r"\|"),
                ]
            )
            + " |"
        )

    righe.extend(
        [
            "",
            "## Note",
            "",
            (
                "- Ogni lezione usa il formato "
                "`[numero, data, ora iniziale, ora finale, argomento, "
                "stato video, stato PDF]`: il marcatore `\"m\"` "
                "in posizione 5 indica il video mancante e quello "
                "in posizione 6 il PDF mancante. `non previsti` indica un corso PDF-only."
            ),
            (
                "- La colonna **Indice cliccabile** riassume, per ogni "
                "corso, i risultati del file "
                "`documentazione/indici-book.csv`: `sì` se tutti i "
                "volumi hanno l’indice, `no` se nessuno lo ha, e "
                "`parziale (n/totale)` negli eventuali casi misti."
            ),
            "",
        ]
    )

    return "\n".join(righe)


def main() -> None:
    """
    Analizza tutti i file dei corsi e scrive l'inventario.
    """
    if not CARTELLA_CORSI.is_dir():
        raise SystemExit(
            f"Cartella non trovata: {CARTELLA_CORSI}"
        )

    indici_books = leggi_indici_books(FILE_INDICI)
    corsi = []
    for c in leggi_corsi():
        lezioni = [r["dati"] for r in c["lezioni"]]
        corsi.append(Corso(
            file=c["file"], nome=c["nome"] or c["file"], lezioni=len(lezioni),
            video_mancanti=[str(d[0]) for d in lezioni if valore_mancante(d, 5)] if c["video"] else ["non previsti"],
            pdf_mancanti=[str(d[0]) for d in lezioni if valore_mancante(d, 6)],
            books=[(d.get("titolo", ""), d.get("file", "")) for d in c["documenti"] if d.get("sezione") == "book"],
            indici_books=indici_books,
        ))

    FILE_OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    FILE_OUTPUT.write_text(
        genera_markdown(corsi),
        encoding="utf-8",
    )

    print(
        f"Analizzati {len(corsi)} file."
    )

    print(
        f"Creato {FILE_OUTPUT.relative_to(RADICE)}"
    )


if __name__ == "__main__":
    main()
