# Manuale operativo — HomePage2026

Revisione del 14 dicembre 2026. Per architettura e decisioni vedere
[PROGETTO.md](../PROGETTO.md); per GA4 [analytics.md](analytics.md).
I comandi sono per Terminale macOS (zsh); il codice JS/HTML non va incollato
come comando shell. Operare sui file effettivi, non sulle copie in vecchie chat.

## 1. Ambiente di lavoro e Git

```sh
cd ~/Projects/HomePage2026
git status --short
git branch --show-current
git pull --ff-only
```

Controllare prima le modifiche locali; non sovrascriverle. Branch `nuovo-sito`.
Per il collaudo, in una finestra di Terminale:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Aprire `http://localhost:8000/nuova-home.html`; visitare pagina e indici,
controllare console, schermo stretto, breadcrumb e URL. Ctrl+C arresta il server.
A fine intervento:

```sh
git diff --check
git --no-pager diff --stat
git status --short
# git add solo i percorsi effettivamente voluti
git diff --cached --check
git --no-pager diff --cached --stat
# git commit -m "Descrizione precisa"
# git push
```

Non includere modifiche preesistenti (per esempio al TODO) per errore. Verificare
il risultato anche sul sito pubblicato. Il pull aggiorna i sorgenti, non i media.
Per consegnare sorgenti a una nuova sessione di lavoro, creare uno ZIP mirato
nei Downloads, senza AVI/PDF, dati riservati o fonti storiche pesanti. Attenzione:
`git ls-files` non include nuovi file non tracciati; verificarli separatamente.

## 2. Apertura di un corso

1. Stabilire codice e famiglia canonici, ad es. `AM1/AM1_27` o `Precorsi/PCM_26`.
2. Creare pagina HTML e JS copiando una pagina recente della stessa famiglia
   (o usare `modello-pagina-corso.html`); adeguare titolo, breadcrumb, script e sezioni.
3. Definire `NomeCorso`, `ArchivioCorso`, `PrefissoFile`, eventuale
   `CifreNumeroLezione`, `SchedaCorso`, `DocumentiCorso` e `Lezioni`.
   Non introdurre `Percorso` né nuovi link a Tablet.
4. Aggiungere voce nell'indice della famiglia e, se pertinente, in `AD_Corsi.html`.
5. Predisporre `Live/Corso`, il magazzino pubblico e le sottocartelle pertinenti.
6. Collaudare e pubblicare. Non annunciare materiale ancora assente.

Nel Precorso 2026 sono state archiviate solo le prime otto lezioni tenute da
Massimo, non l'intera edizione. Il 2025 resta l'edizione di riferimento.

## 3. Gestione delle lezioni

Una voce per ora/lezione secondo il diario, senza distinguere teoria ed esercizi
come tipi diversi di didattica. Argomenti sintetici ma completi, in testo semplice.
Date e orari reali; evitare deduzioni dall'orario nominale quando ci sono recuperi.
Non usare i blocchi commentati come lezioni effettive. Verificare:

```sh
node --check js/corsi/AM1_27.js
python3 strumenti/verifica_lezioni.py --corso AM1_27 --dry-run
```

I PDF delle lavagne e gli AVI hanno lo stesso identificativo della lezione.
Mantenere gli originali Jnt e Camrec. Per registrazioni storiche vedi i controlli
in `documentazione/CONTROLLO-*.md` e il documento di migrazione.

## 4. Trasferimenti sul server UniPi

Esempio reale PCM_26 (adattare famiglia, corso e nomi). Prima verificare che
`ssh unipi` funzioni e che i file esistano e siano effettivamente disponibili
in locale: OneDrive può mostrare segnaposto non scaricati.

```sh
ssh unipi 'mkdir -p public_html/ArchivioDidattico/Precorsi/PCM_26/Avi public_html/ArchivioDidattico/Precorsi/PCM_26/Pdf public_html/ArchivioDidattico/Precorsi/PCM_26/Documenti'
cd ~/Library/CloudStorage/OneDrive-UniversityofPisa/Live/PCM_26
ls -lh Avi/PCM_26_L*.avi Pdf/PCM_26_L*.pdf TeX/PCM_26_Book.pdf
scp Avi/PCM_26_L*.avi unipi:public_html/ArchivioDidattico/Precorsi/PCM_26/Avi/
scp Pdf/PCM_26_L*.pdf unipi:public_html/ArchivioDidattico/Precorsi/PCM_26/Pdf/
scp TeX/PCM_26_Book.pdf unipi:public_html/ArchivioDidattico/Precorsi/PCM_26/Documenti/
ssh unipi 'cd public_html/ArchivioDidattico/Precorsi/PCM_26 && chmod 644 Avi/*.avi Pdf/*.pdf Documenti/*.pdf && ls -lhR .'
```

Per un corso già archiviato, sostituire Live con il ramo definitivo. Evitare
trasferimenti massivi o sovrascritture non volute: SCP sostituisce un file con
lo stesso nome. Usare i soli file da aggiungere/aggiornare. Permessi del server:
`755` per directory, `644` per file. OneDrive ha prodotto file con permesso
`700` nel caso PCM_26, perciò il controllo è essenziale. Non inviare Camrec,
Jnt, sorgenti TeX o file ausiliari. Nessuna conversione MP4, nessuna duplicazione
sotto Tablet. Collaudo dei link dal browser o con gli strumenti sotto.

## 5. Book: dal JS al TeX e al PDF

Il prototipo è in `strumenti/modelli/book.tex.in`; il generatore
`strumenti/genera_book.py` legge le lezioni attive dal JS, usa il prefisso e
la larghezza canonici, verifica tutti i PDF richiesti e produce un sorgente
standalone. Non sovrascrive un TeX esistente senza `--force`. Non compila.
Esempio PCM_26 (ora archiviato):

```sh
cd ~/Projects/HomePage2026
python3 strumenti/genera_book.py PCM_26 \
  --nome 'Precorso di Matematica' --anno 2026 --etichetta-anno Anno \
  --inizio 1 --fine 8 --spazio-indice 0.5ex \
  --output "$HOME/Library/CloudStorage/OneDrive-UniversityofPisa/VideoLezioni/Corsi_Universitari/Precorsi/PCM_26/TeX/PCM_26_Book_nuovo.tex"
```

Esempio AM1 2026/27, secondo volume provvisorio (per una nuova generazione):

```sh
python3 strumenti/genera_book.py AM1_27 \
  --nome 'Analisi Matematica I' --anno 2026/2027 \
  --volume 'Volume 2 -- Christmas Edition' --inizio 49 --fine 68 \
  --output "$HOME/Library/CloudStorage/OneDrive-UniversityofPisa/Live/AM1_27/TeX/AM1_27_Book2_nuovo.tex"
```

Usare nomi nuovi per una prova; soltanto dopo confronto sostituire il sorgente
canonico e il PDF. Per Book1 usare 1–48 e Volume 1. Il secondo semestre
completerà Book2: aggiornare l'intervallo e togliere Christmas Edition.
I book storici con numerazioni anomale o PDF mancanti richiedono revisione
manuale: il generatore rifiuta buchi, non li maschera.

Compilare con pdfLaTeX almeno due volte (TeXShop), dalla cartella `TeX`:
le lavagne si trovano in `../Pdf/`. Conservare `.tex` e `.pdf`. Il template
mantiene frontespizio, indice cliccabile, segnalibri, cornice, intestazioni
pari/dispari e numero lezione a piè di pagina. Il titolo del precorso è
`Anno 2026`, non A.A. 2026/27. Impaginazione fronte-retro: prima lezione a
destra e pagine bianche davvero bianche mediante ridefinizione di
`\cleardoublepage`, senza pacchetto emptypage.

Gli argomenti devono funzionare nei segnalibri PDF: niente formule in math mode,
macro di abbellimento o virgolette TeX doppie; il generatore normalizza frecce e
virgolette e protegge i caratteri riservati. Controllare la resa delle parole e
l'indice, non solo il successo della compilazione. Per testi con simboli insoliti
può essere necessaria una correzione manuale. Non toccare il JS per compensare
un problema esclusivamente tipografico del book.

**Diagnostica OneDrive/TeXShop:** `fclose: Operation timed out` seguito da
`Runaway argument` / `File ended while scanning use of \@writefile` è compatibile
con un `.aux` troncato. Chiudere l'anteprima, eliminare solo gli ausiliari
specifici del book e ricompilare due volte. Se ricapita, lavorare in una cartella
puramente locale con struttura `TeX`/`Pdf`, poi riportare solo il PDF/TeX finali.
Se Anteprima/Acrobat leggono il PDF ma TeXShop no, non presumere un errore del
sorgente. Non eliminare il PDF o il TeX con i file rigenerabili.

Pubblicare il PDF finale in `Documenti/` sul server e aggiungere al JS:

```js
{ sezione: "book", file: "AM1_27_Book2.pdf",
  titolo: "Stampato integrale delle lezioni",
  nota: "Volume 2 — Christmas Edition — Lezioni 49–68" }
```

Verificare il collegamento effettivo e aggiornare `indici-book.csv` soltanto
dopo aver accertato l'indice cliccabile nel PDF definitivo.

## 6. Registro ufficiale delle lezioni

Usare il modello `.xls` originale richiesto dall'Ateneo. Il 14 dicembre 2026
l'importazione delle 68 ore AM1 è riuscita al primo tentativo. Strategia:
modificare il binario XLS senza conversione intermedia in XLSX o CSV, preservando
formule, protezione, colonne nascoste, menu a tendina e formati numerici.
Date e orari sono valori nativi Excel, non stringhe da adattare a separatori
locali. Le formule del modello producono giorno e ore accademiche. Verificare
le date nascoste del periodo (nel modello storico erano 2010/11).

Per AM1: 68 righe separate, tutte `lezione` (anche le ore di esercizi), testi
identici al diario revisionato; periodo usato 01/09/2026–30/09/2027. Controllare
numero di righe, totale ore, ordine e eventuali date/orari anomali. Non cambiare
indiscriminatamente il periodo se l'Ateneo fornisce un modello diverso.

Il procedimento ha funzionato ma lo script binario della sessione non è presente
nel repository: non esiste ancora un generatore riutilizzabile qui. Non simulare
un aggiornamento con openpyxl (non supporta XLS) o convertire il modello senza
un collaudo. Conservare modello e registro compilato fuori dal repository
pubblico. Verificare l'esito reale dell'importazione nel portale.

## 7. Chiusura del semestre

- Aggiornare le lezioni reali, pubblicare AVI/PDF e controllare i link.
- Compilare e importare il registro ufficiale.
- Generare i book opportuni, pubblicarli e integrare `DocumentiCorso`.
- Verificare la pagina del corso e gli indici; commit e push selettivi.
- Annuncio agli studenti (Teams), eventuali prenotazioni e informazioni d'esame.
- Se il corso continua nel semestre successivo, lasciare il materiale in Live.
  AM1_27 rimane in Live dopo il 14 dicembre; PCM_26 è già concluso.

## 8. Fine corso: archiviazione OneDrive

Verificare la struttura di una edizione precedente con `find` e accertarsi che
non esistano già destinazioni conflittuali. Esempio PCM_26, eseguito il 14/12:

```sh
cd ~/Library/CloudStorage/OneDrive-UniversityofPisa
find Live/PCM_26 -type f | sort
ls -ld Recording_Originali/Lezioni_Universitarie/Precorsi/PCM_26 VideoLezioni/Corsi_Universitari/Precorsi/PCM_26
```

Se entrambe le destinazioni non esistono, procedere senza sovrascrivere:

```sh
mkdir -p Recording_Originali/Lezioni_Universitarie/Precorsi/PCM_26
mv -n Live/PCM_26/Camrec/*.camrec Recording_Originali/Lezioni_Universitarie/Precorsi/PCM_26/
# Controllare eventuali altri originali (Camproj, ecc.) prima di rmdir.
rmdir Live/PCM_26/Camrec && mv -n Live/PCM_26 VideoLezioni/Corsi_Universitari/Precorsi/
```

Per un corso con sorgenti diversi, adattare lo spostamento e non procedere se
Camrec contiene altri file. `rmdir` non cancella directory non vuote. Il resto
(Avi, Jnt, Pdf, TeX) va insieme in VideoLezioni. Controllare numero e nomi dei
file nelle due destinazioni e assenza del corso da Live. Non usare `rm -rf`.
PCM_26: 8 per ciascuno dei quattro formati e 1 book PDF + TeX.
Facoltativo: rimuovere i soli ausiliari `.aux`, `.log`, `.out`, `.toc`,
`.synctex.gz` del book dopo il collaudo; non cancellare sorgenti.

## 9. Inventari e verificatori

Dalla radice del repository:

```sh
python3 strumenti/genera-inventario.py
python3 strumenti/verifica_lezioni.py --dry-run
python3 strumenti/verifica_lezioni.py --corso PCM_26 --tutte
python3 strumenti/verifica_documenti.py
python3 strumenti/genera_inventario_lezioni.py --self-test
python3 strumenti/genera_inventario_lezioni.py --preview
```

`verifica_lezioni.py` controlla per default primo/ultimo link di ciascun formato;
`--tutte` controlla tutti quelli previsti e può richiedere molte richieste.
`--corso` è ripetibile. Il dry-run non usa la rete. Rispetta i flag `m`, il
PDF-only e il numero logico del file. `audit_media.py` è ora un alias del
verificatore, non il vecchio audit dei percorsi Tablet. Report nei Downloads.
I link statici speciali e i ricevimenti vanno verificati separatamente.
`verifica_documenti.py` controlla i riferimenti dei JS; non tutte le pagine
statiche. Un HTTP positivo non certifica la validità del contenuto audiovisivo.

L'inventario fisico richiede gli archivi OneDrive reali e le cartelle dei corsi
attivi in Live. Il generatore scopre i corsi dai JS, non da una lista fissa;
se trova lo stesso corso in Live e nell'archivio, si ferma. `--preview` scrive
una copia temporanea e confronta con il CSV canonico. Sono ammesse aggiunte di
lezioni e recuperi dei sorgenti secondo le regole precedenti, non scomparse o
regressioni. Esaminare riepilogo e note prima di `--apply`. I file riconosciuti
per nome non sono necessariamente già scaricati o integri: per la verifica
fisica occorre aprirli o confrontare dimensioni/hash. Non forzare l'inventario
se OneDrive non è disponibile. La variabile `HOMEPAGE_ONEDRIVE` consente di
indicare una radice diversa. Il CSV non va inventato a partire dal solo JS.

`recupera_vecchio_hd.py` e `correggi_nomi_precorsi.py` sono strumenti storici
specifici (HD250-1), non procedure ordinarie. Non usare opzioni di copia/rinomina
senza rivedere il piano. I documenti di migrazione spiegano i casi particolari.

## 10. Diagnostica e pulizia

Tabella lezioni vuota: verificare console, ordine degli script, `node --check`,
`Lezioni`, `ArchivioCorso`, `PrefissoFile` e ID del tbody. Non introdurre di nuovo
`Percorso`. Link 404/403: controllare nome canonico, padding, estensione,
percorso e permessi sul server; non correggere i dati storici alla cieca.
Problemi di PDF in Firefox: provare profilo pulito/privato, link diretto e altro
lettore prima di cambiare migliaia di link. Analytics: seguire la nota dedicata.
OneDrive: distinguere file esistente, segnaposto e file realmente leggibile;
non lanciare operazioni massive quando la sincronizzazione dà timeout.

Mantenere la rumenta temporanea nei Downloads o in `/tmp`, non nel repository
né sul Desktop; eliminare soltanto materiale rigenerabile dopo aver verificato
il risultato. Aggiornare TODO e inventari con esiti verificati.
