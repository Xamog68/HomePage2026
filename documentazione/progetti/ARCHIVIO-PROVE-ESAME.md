# Grande Archivio delle Prove d'Esame

**Stato:** progetto futuro, non avviato. Scheda di indirizzo del 16 dicembre 2026.

## Motivazione

Estendere l'Archivio Didattico con una raccolta sistematica delle prove effettivamente assegnate negli anni: testi, risposte, soluzioni e materiali di correzione, quando disponibili e pubblicabili. L'archivio deve essere utile sia agli studenti sia alla conservazione della memoria didattica, con una struttura comparabile, per chiarezza e manutenibilità, a quella delle videolezioni.

Non è un progetto per generare nuovi compiti o quiz, né per duplicare gli eserciziari. Le prove storiche vanno conservate nella loro identità e collocate nel corretto contesto (insegnamento, corso di laurea, anno, modalità d'esame). Eventuali raccolte tematiche o quiz interattivi potranno essere sviluppi separati.

## Punto di partenza verificato

Nello ZIP di revisione del repository del dicembre 2026 è presente `fossili/archivio-didattico/AD_ProveEsame.html`, intitolato "Archivio Didattico - Prove d'esame", attribuito a Massimo Gobbino e Marina Ghisi. La pagina visibile mostra "Work in progress", ma contiene un blocco HTML commentato con due sezioni, `Test d'esame` e `Scritti d'esame`.

Le tabelle menzionano prove e raccolte dal 1999 al 2007, di Analisi Matematica/Matematica per Informatica, Ingegneria Elettronica, Ingegneria delle Telecomunicazioni e altri casi da rileggere. Riportano anno, corso di studi, materia, crediti e link storici sotto `Files/HP_AD/`, con nomi quali `E99_TE.pdf`, `E99_TER.pdf`, `I03_CS.pdf`, `T05_TE.pdf`, `C07_CS.pdf`. Alcuni file di risposte sono condivisi fra più righe (ad esempio `T_TER.pdf`). Il blocco contiene anche indicazioni sulle modalità di somministrazione dei test e sui punteggi: informazioni storiche, non regole da applicare agli esami attuali.

Questi riferimenti sono piste di ricerca, non una conferma dell'esistenza o pubblicazione attuale dei PDF. Non è stato svolto alcun controllo HTTP o accesso ai dischi per questa scheda. Conservare il fossile: non riattivarlo semplicemente come nuova pagina pubblica.

Nell'archivio attivo, `AD_Index.html` separa videolezioni, corsi in corso, eserciziari e presentazione del progetto. `AD_Esercizi.html` riguarda gli eserciziari. La nuova sezione prove d'esame dovrà essere distinta, pur consentendo rimandi pertinenti. Il TODO cita anche testi e correzioni associati a ricevimenti storici: verificare se rappresentino prove da censire (ad esempio SAnna_15), evitando duplicazioni.

## Fase 1 — Archeologia e perimetro

1. Definire con il responsabile quali insegnamenti, anni, coautori e istituzioni includere. Non limitarsi automaticamente ai 45 corsi con videolezioni: potrebbero esserci prove di corsi precedenti o senza registrazioni.
2. Estrarre dal fossile tutte le righe, gli URL e le note di contesto, preservando il rapporto tra raccolte, testi e risposte condivise. Cercare ulteriori riferimenti nelle pagine storiche e attuali, compresi eventuali rimandi da pagine di corsi, ricevimenti e libri.
3. Individuare le fonti effettive: server UniPi e vecchi percorsi pubblici, OneDrive, archivi personali/locali e supporti storici (solo quelli indicati o autorizzati dal responsabile). I percorsi specifici delle raccolte di esami non sono ancora noti: non inventarli. Iniziare con inventari di nomi e metadati in sola lettura, poi esaminare i contenuti pertinenti.
4. Riconoscere PDF, scansioni, immagini, sorgenti TeX e dipendenze, versioni, soluzioni, correzioni manoscritte o video e raccolte contenenti più prove. Non dedurre date e associazioni dal solo nome: confrontare frontespizi, intestazioni, sorgenti e altri elementi documentali.
5. Identificare duplicati esatti (hash), revisioni, versioni A/B e raccolte con contenuti sovrapposti. Conservare provenienza, nomi storici e relazioni. Non eliminare automaticamente duplicati apparenti.

Produrre una mappa delle fonti consultate, copertura temporale e per insegnamento, quantità effettive, lacune e piste di recupero. Distinguere "non trovato", "accesso non riuscito", "non applicabile", "non ancora cercato" e "assenza confermata". Un inventario dei file rinvenuti non equivale al calendario di tutti gli appelli realmente avvenuti.

## Fase 2 — Catalogo delle prove

Unità fondamentale: **singola prova effettivamente assegnata**, non singolo file. Uno stesso PDF può raccogliere più prove; una prova può avere molte varianti e materiali, e una raccolta di risposte può riferirsi a più prove.

Dati minimi proposti per prova:

| Campo | Significato |
|---|---|
| ID stabile | Identificatore indipendente dal percorso del file |
| Insegnamento | Titolo storico e, quando identificabile, codice/famiglia attuale |
| Corso di studi / istituzione | Contesto di assegnazione; eventuale sede |
| Anno accademico / data | Conservare la precisione effettivamente nota, senza date inventate |
| Tipo | Compitino, test, scritto, recupero, altra tipologia documentata |
| Sessione / numero | Se noto, distingue prove diverse dello stesso corso |
| Varianti | Versioni distinte della medesima prova, quando documentate |
| Responsabili/autori | Se pertinenti e verificati |
| Materiali | Testi, risposte, soluzioni, correzioni, sorgenti, eventuali raccolte |
| Provenienza | Fonte, percorso storico, riferimenti e metodo di attribuzione |
| Completezza | Stato delle componenti e lacune note |
| Pubblicabilità | Pubblico, approvato, da valutare, escluso; motivo se necessario |
| Note | Eccezioni, regole storiche, attribuzioni dubbie, legami con altre prove |

Prevedere un secondo inventario dei materiali, con file/versione, tipo, hash, formato, dimensione, pagine, percorso originale, reperibilità e stato di pubblicazione; relazione molti-a-molti tra prove e materiali, con intervalli di pagina ove noti. Separare le date di svolgimento da quelle di creazione o modifica del file.

Candidati a prodotti permanenti (nomi e schema non definitivi):

- `documentazione/INVENTARIO-PROVE-ESAME.md`: sintesi, criteri, copertura e lacune;
- `documentazione/INVENTARIO-PROVE-ESAME.csv`: una riga per prova;
- inventario dei materiali e tabella delle associazioni prova/materiale, se necessario;
- strumenti di censimento, validazione e aggiornamento, con anteprima e conservazione delle annotazioni manuali.

I dati pubblicati nel sito devono provenire da una proiezione controllata del catalogo, non dal riversamento indiscriminato dell'inventario interno (che può contenere percorsi locali e riferimenti riservati).

## Fase 3 — Progettazione della consultazione pubblica

Proporre un modello grafico coerente con HomePage2026, solo dopo aver conosciuto la natura delle raccolte. Una possibile soluzione: nuova sezione raggiungibile da `AD_Index.html`, organizzata per famiglia di insegnamento e anno, con filtri leggeri per tipologia; rimandi anche dalle pagine dei corsi corrispondenti. Il nome della pagina, la struttura dei dati JS e i percorsi definitivi sul server devono essere approvati prima della realizzazione.

Per ogni prova rendere chiaramente visibili data/anno, insegnamento, tipo, eventuali varianti e collegamenti distinti per testo, risposte e soluzioni/correzioni. Non mostrare link a materiali indisponibili; indicare l'eventuale incompletezza. Aprire i PDF in una nuova scheda, coerentemente con le preferenze del sito. Conservare i collegamenti storici funzionanti e non alterare il contenuto originale dei compiti per uniformarne l'aspetto.

Il sito resta statico salvo motivata decisione diversa; preferire dati strutturati e strumenti riutilizzabili. Le pagine non devono richiedere modifiche manuali ripetitive a ogni nuova prova. Valutare accessibilità, navigazione da mobile e coerenza con analytics, senza introdurre nuove raccolte di dati personali.

## Fase 4 — Pilota, pubblicazione e manutenzione

- Scegliere una raccolta recente ben documentata e una storica eterogenea, dopo l'inventario. Costruire il catalogo pilota e una proposta di interfaccia; verificare la corrispondenza tra metadati, file e prove reali.
- Sottoporre struttura, scelta dei materiali pubblicabili e resa grafica al responsabile. Estendere solo dopo approvazione.
- Preparare trasferimenti selettivi sul server con anteprima, controlli di integrità e permessi coerenti (644 file, 755 directory); nessuna cancellazione automatica. Verificare link, accessibilità e rollback. Tenere separata la pubblicazione delle pagine da quella dei media.
- Documentare la procedura ordinaria per aggiungere una nuova prova dopo un esame, con controlli di completezza e autorizzazione alla pubblicazione.

## Vincoli

- Censimento iniziale in sola lettura. Non spostare, rinominare, cancellare o pubblicare originali senza approvazione.
- Escludere elaborati nominativi degli studenti, voti, verbali, dati personali, materiali riservati e prove future non ancora assegnate; censire solo i metadati strettamente necessari e autorizzati. Verificare diritti e coautori prima di pubblicare materiale non già pubblico. Non trattare la presenza in archivio come consenso alla pubblicazione.
- Preservare file storici, attribuzioni, versioni e collegamenti esistenti; non confondere testi d'esame reali, esercitazioni e bozze.
- Non ricostruire arbitrariamente informazioni mancanti. Usare identificatori stabili, evidenze e livelli di certezza.
- Coordinare l'eventuale nuova organizzazione del repository con la Grande Riforma Urbanistica, senza renderla un prerequisito del censimento.

## Delega e consegna

Claude può svolgere un'indagine indipendente su un campione autorizzato di raccolte, riconoscere schemi di denominazione e proporre un metodo di estrazione dei metadati. Work può eseguire inventario, confronti, prototipo di consultazione e collaudi, una volta disponibili gli accessi. Nessuno dei due deve pubblicare materiale o modificare l'archivio originale nella fase esplorativa.

Prima consegna attesa: mappa delle fonti, inventario iniziale verificabile, esempi delle principali casistiche, elenco delle lacune e proposta del catalogo. Non è ancora necessario creare pagine pubbliche. La stima del lavoro dipende dalla quantità e dalla qualità dei materiali trovati, al momento non note.
