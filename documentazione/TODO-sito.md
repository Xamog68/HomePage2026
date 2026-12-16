# TODO — HomePage2026

Situazione ricostruita al 14 dicembre 2026. Le voci aperte del vecchio restauro
sono conservate qui; il diario completo originale (incluse le voci risolte)
è in [storico/TODO-sito-2026-08-26.md](storico/TODO-sito-2026-08-26.md).
Non correggere dati storici sospetti senza fonte e commit dedicato.

## Priorità operative

- [ ] Verificare il push e il collaudo pubblico finale di PCM_26, se non già fatti.
- [ ] A fine settimana aprire prenotazioni e comunicare informazioni del compitino invernale AM1.
- [ ] Rigenerare inventario fisico sul Mac: `--preview`, esaminare le variazioni e poi `--apply`. Il CSV di agosto non è stato alterato offline.
- [ ] Collaudare sul Mac gli strumenti aggiornati, inclusi i verificatori HTTP e il generatore book; non sono stati eseguiti sui media remoti nella revisione documentale.
- [ ] Verificare l'indice cliccabile dei PDF definitivi AM1_27_Book1/2 e aggiornare `indici-book.csv`.
- [ ] Conservare un generatore riproducibile per il registro ufficiale XLS; il metodo è documentato, ma non il codice della modifica binaria riuscita.
- [ ] A fine secondo semestre completare Book2 AM1, rimuovere Christmas Edition; decidere intervalli ulteriori se necessari.

## Archivio e recupero

- [ ] Confrontare globalmente Magazzino e OneDrive per AVI/PDF e documenti (dimensioni/hash, non solo nomi).
- [ ] Indagare i JNT e CAMREC marcati `?` nell'inventario, senza considerarli perduti in assenza di prova.
- [ ] Recuperare localmente i Documenti/Book pubblici non ancora conservati su OneDrive, dove opportuno.
- [ ] Rigenerare i book ancora usati privi di indice cliccabile; usare `indici-book.csv` come base, verificando le situazioni dubbie.
- [ ] Verificare se ALAM2_14_Bookbis.pdf è soltanto un residuo storico (non richiamato nello snapshot di agosto).
- [ ] Normalizzare eventualmente i link statici speciali e i ricevimenti che usano Tablet (AM1_09, AM12_07/08, AM2_07, SAnna_15), solo dopo verifica degli URL canonici. Lasciare intatti i redirect per i vecchi link; mantenere MEDIA.lezioni finché usato.

## Controlli storici da non perdere

- [ ] SA12: campo Anno (target secondo anno SSSUP, scheda storica Primo).
- [ ] SA15: la sezione Ricevimento è presente nel codice, ma verificare anche la disponibilità effettiva di testo e correzioni AVI/PDF.
- [ ] CdV_16 L48: data 26/12/2015; CdV_17 L37–38: 27/11/2016 dopo 30/11/2016; IstAM_19 L29–30: 29/11/2018 prima del 5 novembre. Verificare fonti, non correggere per congettura.
- [ ] IstAM_20 L1/L37 audio mancante, L36 inascoltabile: decidere se mantenere AVI con nota o marcarlo missing.
- [ ] Verificare e correggere U+FFFD nei JS storici SAnna_10, SAnna_11, SAnna_13 con confronto delle fonti.

## Navigazione, grafica e strumenti

- [ ] Collaudo manuale delle pagine migrate e degli indici: breadcrumb, console, finestra larga/stretta, card, tabelle lunghe, licenza, assenza di main/header duplicati.
- [ ] Eventuali rifiniture CSS (componenti/layout/varianti/responsive, colori, ombre, padding, larghezze).
- [ ] Decidere destino di AD_Video_vecchio.html se ancora presente localmente; non presumere che lo ZIP dei file tracciati lo includa.
- [ ] Precorsina: definire perimetro, affidabilità dei metadati, indice per lezione/prerequisiti e gestione dei media mancanti/condivisi.
- [ ] Controllare che le Esplorazioni GA4 siano popolate come previsto (vedi analytics.md).

## Decisioni consolidate / non riaprire senza motivo

- Percorsi dinamici delle lezioni: eliminato Percorso, usare ArchivioCorso e PrefissoFile. Redirect storici da conservare.
- Solo AVI, niente MP4 di routine; permessi 644 per media pubblicati.
- Separare commit tematici, usare diff/check, non sovrascrivere modifiche locali.
- Book fronte-retro con pagine bianche pulite; argomenti compatibili con segnalibri PDF.
- Registro: modello XLS originale con date/orari numerici; niente conversioni alla cieca.
- OneDrive: Live per corsi attivi; Camrec originali nel ramo Recording_Originali, tutto il resto in VideoLezioni.
- ZIP e rumenta nei Downloads, non sul Desktop.

## Riorganizzazione strutturale del repository

Progetto da affrontare in una sessione dedicata,
eventualmente mediante ChatGPT Work.

### Obiettivi

- Ridurre drasticamente l'affollamento della directory radice.
- Separare il sito pubblico dall'ambiente di manutenzione.
- Raggruppare gli strumenti per funzione.
- Separare documentazione corrente e documentazione storica.
- Individuare script obsoleti, duplicati e residui sperimentali.
- Rendere esplicita e ripetibile la procedura di pubblicazione.

### Metodo di lavoro

1. Inventario completo dei file, anche non tracciati da Git.
2. Classificazione funzionale di ogni file.
3. Analisi delle dipendenze e dei percorsi relativi.
4. Proposta della nuova struttura, da approvare prima
   di effettuare gli spostamenti.
5. Riorganizzazione mediante git mv.
6. Adeguamento di script, configurazioni e documentazione.
7. Collaudo sistematico e confronto prima/dopo.

### Vincoli inderogabili

- Nessuna modifica degli URL pubblici esistenti.
- Nessuna perdita di materiale storico.
- Conservazione dei redirect.
- Nessuna modifica non necessaria dei contenuti didattici.
- Nessuna pubblicazione accidentale di strumenti interni.
- Lavorare su un branch dedicato.
- Nessun deploy sul server prima del collaudo e
  dell'approvazione finale.

La struttura definitiva non è ancora decisa.
Evitare riorganizzazioni puramente cosmetiche.

## Grandi progetti futuri — Wishful Thinking 2027

Progetti documentati ma non ancora avviati.

- [ ] [Grande Riforma Urbanistica](progetti/RIFORMA-URBANISTICA.md)
- [ ] [Grande Bonifica dei Book](progetti/BONIFICA-BOOK.md)
- [ ] [Grande Archivio delle Prove d'Esame](progetti/ARCHIVIO-PROVE-ESAME.md)
