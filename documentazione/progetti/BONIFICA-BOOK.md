# Grande Bonifica dei Book

**Stato:** progetto futuro, non avviato. Scheda di indirizzo del 16 dicembre 2026.

## Motivazione e perimetro

I book sono gli stampati integrali delle lavagne delle lezioni. Sono stati prodotti con sistemi differenti nel corso di molti anni. Alcuni non hanno un indice, altri hanno segnalibri PDF con artefatti di codifica (i cosiddetti caratteri cinesi). Non è ancora noto quali e quanti volumi presentino ciascun difetto.

La situazione di partenza del dicembre 2026 è di circa 73 book linkati, 45 corsi e 2.976 lezioni censite (2.969 PDF individuali risultanti presenti nell'inventario fisico). Il conteggio dei book va ripetuto e verificato; non è una lista chiusa. Il primo obiettivo è conoscere il patrimonio, non modificare i volumi.

**Sono da svolgere tutte e tre le fasi preliminari: censimento dei book, diagnostica dei PDF e censimento della possibilità di ricrearli.** La successiva riparazione o rigenerazione resta una decisione separata, da prendere dopo aver visto i risultati e approvato i prototipi.

## Fonti e infrastruttura disponibile

- `js/corsi/*.js`: `DocumentiCorso`, sezioni `book`, `ArchivioCorso`, `PrefissoFile`, numerazione, diario e flag delle lezioni. Usare il lettore esistente `strumenti/dati_corsi.py` / `leggi-corsi.js`, che legge i dati effettivi e non i blocchi commentati.
- Pagine HTML: verificare anche eventuali riferimenti statici a book che non passano dai dati JS; distinguere sito attivo e fossili.
- `documentazione/INVENTARIO-CORSI.md`, `INVENTARIO-LEZIONI.csv`, `indici-book.csv`: basi da incrociare, non sostituti dell'analisi dei PDF. Non perdere le annotazioni precedenti.
- Server UniPi: alias `unipi`, `public_html/ArchivioDidattico/<ArchivioCorso>/Documenti/` per i book canonici; base pubblica `https://pagine.dm.unipi.it/gobbino/`. Verificare anche gli eventuali percorsi speciali, senza rimuovere i redirect di `Tablet`.
- OneDrive sul Mac: `~/Library/CloudStorage/OneDrive-UniversityofPisa/`; per i corsi archiviati, `VideoLezioni/Corsi_Universitari/<ArchivioCorso>/` e relative cartelle `Pdf/`, `TeX/`, eventuali altri documenti; per quelli in corso, `Live/<codice>/`. Cercare eccezioni storiche e copie nel Magazzino quando autorizzato. Non presumere che tutti i book pubblici siano presenti localmente.
- `strumenti/genera_book.py`, `strumenti/modelli/book.tex.in`: generatore moderno, già disponibile. Attualmente richiede un intervallo contiguo e PDF individuali con nomi standard; le eccezioni storiche richiedono un'estensione o un trattamento esplicito, non aggiramenti silenziosi.

## Fase 1 — Censimento completo e reperibilità

Costruire un inventario a livello di volume, con identificatore stabile (codice corso + file o identificatore equivalente). Conservare il nome esatto, anche se storico. Distinguere book linkati dal sito, book trovati solo negli archivi e varianti/duplicati da verificare (ad esempio il candidato `ALAM2_14_Bookbis.pdf` già citato nel TODO).

Per ogni volume rilevare:

- corso, anno, titolo, volume, file, pagine del sito che lo richiamano;
- URL pubblico e percorso canonico o eccezionale, esito di accesso con data e metodo;
- percorso locale, presenza o reperibilità delle copie, dimensione, numero di pagine, SHA-256 ove leggibile, eventuale differenza fra copia locale e pubblica;
- stato del documento: leggibile, assente dopo ricerca, non accessibile, da verificare. Un timeout OneDrive o HTTP non equivale a un file perduto.

Non scaricare indiscriminatamente l'intero archivio: preferire copie locali già disponibili, poi accesso remoto mirato e caching controllato. Limitare richieste simultanee; nessun dato riservato fuori dall'ambiente autorizzato. Se il pubblico e il locale differiscono, analizzarli come versioni distinte finché il responsabile non stabilisce quella di riferimento.

## Fase 2 — Diagnostica dei PDF e contenuto effettivo

Distinguere tre oggetti diversi, da censire separatamente:

1. **Indice stampato:** pagine iniziali con elenco delle lezioni, descrizioni e/o numeri di pagina.
2. **Indice cliccabile:** annotazioni di link presenti nelle pagine dell'indice; verificarne la destinazione effettiva, non soltanto l'esistenza.
3. **Segnalibri PDF (outline):** albero nella barra laterale del lettore, con testo e destinazioni.

Registrare presenza/assenza/incertezza, conteggi, gerarchia e anomalie. Analizzare caratteri CJK sospetti in un testo italiano, U+FFFD, controlli non stampabili, mojibake, formule/markup mal convertiti, testi vuoti o troncati, destinazioni non valide e duplicati impropri. Non considerare automaticamente errore ogni carattere Unicode non ASCII (accenti e simboli matematici possono essere legittimi); conservare il testo originale e proporre la normalizzazione separatamente.

### Copertura per lezione: requisito centrale

Per ogni book determinare quali lezioni **dovrebbe contenere**, quali **contiene davvero**, e quali risultano mancanti, parziali, duplicate o non identificabili. Non dedurre il contenuto effettivo da un intervallo nel nome del file o dalla sola esistenza di un segnalibro. Distinguere:

- universo delle lezioni attive nel diario JS del corso;
- assegnazione prevista a ciascun volume, quando documentabile (titolo, sorgente TeX, indice, testimonianza); se ignota, registrare l'incertezza;
- inclusioni effettive nel PDF, con pagina iniziale/finale o intervalli multipli, e completezza rispetto alle lavagne individuali;
- lezioni mancanti da un singolo volume previsto, e lezioni non coperte da **nessun** volume del corso;
- sovrapposizioni intenzionali fra volumi, duplicati anomali e PDF condivisi/aggregati da più lezioni.

Non contare come mancante in Book1 una lezione legittimamente prevista in Book2. Gestire esplicitamente le lezioni non ancora svolte, le lavagne non disponibili, le numerazioni non standard e i volumi che includono materiale extra.

### Metodi di identificazione (da combinare)

- Lettura del sorgente TeX originale: inclusioni e intervalli previsti. Espandere macro note o analizzarle manualmente; distinguere i commenti. Il sorgente può non corrispondere al PDF pubblicato.
- Lettura dei segnalibri e dei link interni con una libreria PDF (ad esempio PyMuPDF): titoli, destinazioni risolte, pagine. Conservare evidenze anche se i testi sono corrotti.
- Estrazione del testo dell'indice stampato o delle intestazioni; OCR solo dove necessario, con verifica umana.
- Confronto delle pagine del book con le singole lavagne PDF: rendering, fingerprint del contenuto e confronto visivo, con gestione di scalatura, margini, header/footer e pagine bianche. Un hash dell'intero PDF non basta per riconoscere una pagina inclusa in un altro documento.
- Ispezione manuale dei casi non risolti o ambigui (pagine simili, immagini duplicate, PDF condivisi, materiale mancante).

Per ogni associazione lezione/pagine registrare metodo, evidenza e grado di certezza (verificato, probabile, dubbio, non determinato). Un'associazione congetturale non diventa un fatto nell'inventario. Se un PDF individuale manca ma il book contiene pagine identificabili, segnalarlo come candidato al recupero: l'estrazione richiederà verifica e approvazione separata; non presentarla come identica all'originale senza prova.

## Fase 3 — Sorgenti e rigenerabilità

Censire sorgente TeX originale, eventuali input inclusi, risorse e modello, dipendenze, disponibilità e numero di pagine delle lavagne individuali per ciascuna lezione, gestione di file aggregati e particolarità del volume. Registrare se sorgente e PDF sono coerenti. Separare:

- riparabile conservando le pagine (ad esempio segnalibri difettosi, quando le destinazioni sono certe);
- rigenerabile dal sorgente originale e dagli input effettivamente disponibili;
- ricreabile con il modello moderno dalle lavagne individuali, una volta note inclusioni e ordine;
- ricreabile solo con interventi manuali/recuperi documentati;
- non determinato o bloccato da materiali mancanti.

Per ogni volume motivare la valutazione e indicare le azioni mancanti. Una compilazione riuscita non garantisce di aver conservato tutte le pagine originali.

## Prodotti permanenti proposti

Nomi e schema finale da concordare prima dell'implementazione; evitare duplicati e decidere come evolvere `indici-book.csv` senza perdere dati o rompere i consumatori attuali.

- `documentazione/INVENTARIO-BOOK.md`: sintesi, statistiche, eccezioni e stato dei lavori.
- `documentazione/INVENTARIO-BOOK.csv`: una riga per volume/versione rilevante; reperibilità, metadati, tre tipi di indice, qualità, copertura e rigenerabilità.
- `documentazione/INVENTARIO-BOOK-LEZIONI.csv`: una riga per coppia book/lezione pertinente, anche se assente o incerta, con stato previsto/effettivo, pagine, disponibilità e origine delle lavagne, esito dei confronti, evidenza, note. Prevedere un riepilogo per corso che includa anche le lezioni senza associazione a un volume.
- Eventuali dati diagnostici dettagliati (outline originali, destinazioni, risultati del matching), in formato strutturato leggibile e riproducibile; conservare solo gli artefatti realmente utili.
- Strumenti di censimento e verifica riutilizzabili, con modalità anteprima, selezione per corso/book e riepiloghi globali. Aggiornamenti senza perdita delle annotazioni manuali; controllo delle regressioni prima di scrivere inventari canonici.

Nessuna necessità di introdurre un database o un'interfaccia web per questa prima fase. CSV in UTF-8, convenzione di fine riga coerente con Git e con gli inventari esistenti; schema e significato degli stati documentati.

## Campione pilota e delega

Proporre 4-6 book rappresentativi, scelti dopo una prima ricognizione: recente con sorgente e navigazione corretta (ad esempio PCM_26), multi-volume (AM1_27), con segnalibri corrotti, senza segnalibri/indice, e storico con inclusioni o nomi anomali. I casi problematici specifici vanno identificati, non inventati.

Possibile compitino per Claude: sviluppare e confrontare metodi di riconoscimento delle lezioni nei book storici, partendo dal campione; restituire codice, evidenze, risultati per pagina, ambiguità, precisione rispetto a un piccolo riferimento manuale e limiti. Nessuna sostituzione di PDF. ChatGPT/Work può curare schema degli inventari, diagnostica sistematica, riproducibilità e confronto indipendente dei risultati. Le decisioni storiche o tipografiche restano al responsabile.

## Fasi successive, non ancora autorizzate

1. **Riparazione conservativa:** correggere o aggiungere i segnalibri se contenuto e destinazioni sono certi, conservando pagine e link già validi.
2. **Rigenerazione:** correggere e ricompilare i sorgenti storici quando disponibili e appropriati.
3. **Restyling integrale:** nuovo modello comune con frontespizi, indici, paginazione e fronte-retro; adottare testo semplice nei segnalibri e pagine bianche realmente bianche. Prototipi e approvazione prima dell'estensione sistematica.

Lavorare su copie in area separata. Confrontare visivamente e automaticamente le pagine didattiche, verificare ordine, completezza, link, outline e assenza di alterazioni del contenuto; tenere conto di eventuali cambiamenti di paginazione e deep link esterni. Conservare originali e possibilità di rollback, mantenere nomi e URL pubblici e permessi 644. Nessun aggiornamento del server durante il censimento.

## Condizione di chiusura delle prime tre fasi

Tutti i book individuati risultano censiti, inclusi quelli non accessibili; ogni lezione ha uno stato di copertura motivato per volume e per corso; i tre tipi di indice sono distinti; fonti e possibilità di rigenerazione sono documentate. I casi incerti restano espliciti in una lista di verifiche residue, non sono mascherati da percentuali di successo. Consegna: inventari, strumenti, rapporto sui casi speciali e proposta delle priorità di intervento. Solo allora si decide se e come procedere alla bonifica.
