# HomePage2026

Sorgenti della Home Page e dell'Archivio Didattico di Massimo Gobbino.
Sito statico HTML/CSS/JavaScript: i dati didattici risiedono nei JS dei corsi,
mentre i file pesanti sono sul server UniPi e nell'archivio OneDrive.

## Da dove cominciare

- [PROGETTO.md](PROGETTO.md): architettura e convenzioni correnti.
- [Manuale operativo](documentazione/MANUALE-OPERATIVO.md): procedure ordinarie,
  book, registro, trasferimenti, fine semestre e archiviazione.
- [TODO](documentazione/TODO-sito.md): questioni ancora aperte.
- [Inventario corsi](documentazione/INVENTARIO-CORSI.md): generato dai JS attivi.
- [Analytics](documentazione/analytics.md): implementazione e diagnostica GA4.
- [Migrazione dell'archivio](documentazione/MIGRAZIONE-ARCHIVIO.md): storia,
  recuperi, eccezioni e compatibilità dei collegamenti.

## Avvio rapido sul Mac

```sh
cd ~/Projects/HomePage2026
git status --short
git branch --show-current
python3 -m http.server 8000 --bind 127.0.0.1
```

Aprire `http://localhost:8000/nuova-home.html`. Arrestare il server con Ctrl+C.
Il branch di lavoro documentato è `nuovo-sito`. Controllare eventuali modifiche
locali prima di `git pull --ff-only`; non usare `git reset --hard` per allinearsi.

Per gli strumenti: Python 3 e Node.js; per i book, pdfLaTeX (TeXShop sul Mac).
Per trasferire materiali pubblici su UniPi, alias SSH `unipi` già configurato.
L'accesso al sito locale non implica accesso ai media: i loro URL sono pubblici
sul server UniPi.

## Regole essenziali

- Non modificare la numerazione storica o inventare dati mancanti.
- Per le lezioni, solo AVI e PDF; niente conversione sistematica in MP4.
- I nuovi link usano `ArchivioDidattico`, non `Tablet`.
- Non eliminare i redirect storici e non ripubblicare sorgenti privati.
- Separare i commit di dati, manutenzione e grafica. Aggiungere solo i file voluti.
- File temporanei e pacchetti di lavoro in `~/Downloads`, non sul Desktop.

Aggiornamento documentale: 14 dicembre 2026. La documentazione storica descrive
lo stato alle date indicate, non necessariamente lo stato corrente.
