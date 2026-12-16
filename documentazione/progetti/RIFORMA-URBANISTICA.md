# Grande Riforma Urbanistica

**Stato:** progetto futuro, non avviato. Scheda di indirizzo del 16 dicembre 2026.

## Motivazione

HomePage2026 (`Xamog68/HomePage2026`, branch di lavoro `nuovo-sito`) è cresciuto attraverso il restauro del sito, il recupero dei materiali didattici e l'introduzione di strumenti di manutenzione. La documentazione è stata rinnovata a dicembre 2026, ma la disposizione fisica dei file non è ancora razionale. La radice contiene molte pagine HTML insieme a script, modelli e altri materiali; non è immediatamente evidente cosa sia pubblico, operativo, storico o sperimentale.

L'obiettivo non è un semplice riordino estetico: separare il prodotto pubblicabile dal suo ambiente di sviluppo e manutenzione e rendere il progetto comprensibile a chi lo eredita.

## Risultato desiderato

- Radice essenziale, con README, PROGETTO, configurazioni indispensabili e poche directory funzionali.
- Un albero del sito pubblico con una corrispondenza esplicita ai percorsi di pubblicazione, senza strumenti interni, modelli o residui sperimentali.
- Strumenti organizzati per funzione (pubblicazione, verifica, inventari, generazione, modelli), senza frammentazione artificiosa.
- Documentazione corrente, inventari, fonti storiche e progetti futuri distinguibili.
- Procedura di pubblicazione esplicita, ripetibile, selettiva e documentata; collaudo locale semplice.

Una possibile struttura da discutere (non approvata):

```text
HomePage2026/
  README.md
  PROGETTO.md
  sito/
    pagine HTML, js/, css/, immagini/, ...
  strumenti/
    ...
  documentazione/
    MANUALE-OPERATIVO.md
    TODO-sito.md
    progetti/
    ...
  test/
```

La gerarchia interna del sito pubblico deve tenere conto degli URL esistenti: spostare un HTML sotto `sito/` nel repository non implica aggiungere `/sito/` all'URL pubblico.

## Fasi del lavoro

1. **Inventario in sola lettura.** Censire file tracciati, non tracciati e ignorati pertinenti. Classificare ognuno: pubblico, strumento operativo, modello, configurazione, documento corrente, storico, esperimento, residuo da valutare. Per i casi dubbi motivare la classificazione; non cancellare nulla. Lo ZIP di revisione del dicembre 2026 non contiene tutto il repository reale.
2. **Mappa delle dipendenze.** Link HTML, CSS, JS, asset, riferimenti dinamici, percorsi relativi degli script, configurazioni di pubblicazione, analytics, redirect e link a media esterni. Individuare in particolare i residui in radice, tra cui `audit_media.py`, `audit_orari.py` e `modello-pagina-corso.html`, e verificare il ruolo delle directory `fossili/` e `precorso-materiali/`. Non assumere che un file non linkato sia inutile.
3. **Proposta.** Presentare al responsabile struttura, mappa vecchio -> nuovo, conseguenze sui comandi e sulla pubblicazione, lista di eventuali candidati alla rimozione. Distinguere le modifiche necessarie da quelle puramente cosmetiche. Attendere approvazione.
4. **Realizzazione.** Branch dedicato a partire da uno stato Git noto; spostamenti con `git mv` dove appropriato. Adeguare import, riferimenti, strumenti e documentazione, senza riscrivere i contenuti per ragioni estranee al progetto. Preservare file locali non pertinenti e modifiche dell'utente.
5. **Collaudo.** Confrontare prima/dopo l'insieme dei file pubblicabili e gli URL; verificare link statici e dinamici, rendering delle pagine principali e di corsi rappresentativi, media, breadcrumb, analytics e redirect. Provare gli strumenti di inventario, verifica e generazione; confrontare i loro risultati. Simulare la pubblicazione, senza deploy.
6. **Consegna.** Diff leggibile, rapporti di test, istruzioni di migrazione e rollback; approvazione prima del merge o deploy. Eventuali rimozioni vanno autorizzate separatamente.

## Vincoli inderogabili

- Nessun cambiamento degli URL pubblici; conservare i redirect storici e il caso particolare dei ricevimenti AM1_09 finché necessari.
- Non alterare la struttura canonica dei media su UniPi o la collocazione degli archivi OneDrive in questa operazione.
- Nessuna perdita di materiale storico; niente cancellazioni sulla base del solo nome o della sola assenza di riferimenti.
- Nessun trasferimento accidentale di file privati, documentazione interna o strumenti sul server; nessun deploy non autorizzato.
- Conservare AVI, PDF e convenzioni attuali; non convertire video. Niente credenziali o dati personali nei rapporti.
- Lavorare per commit tematici; verificare il diff e non sovrascrivere cambiamenti locali. Temporanei fuori dal repository, nei Downloads sul Mac.

## Consegne e criteri di accettazione

- Inventario classificato e mappa dei percorsi con eccezioni motivate.
- Struttura approvata e applicata in un branch dedicato; nessun file senza destinazione nota.
- Procedura di pubblicazione e documentazione coerenti con il nuovo albero.
- Collaudi ripetibili; nessuna regressione nota degli URL o dei dati dei corsi. Eventuali verifiche remote non eseguibili esplicitamente marcate come tali.
- Nessuna modifica al sito pubblico prima dell'approvazione finale.

## Delega

Buon candidato per ChatGPT Work, con accesso al repository effettivo e possibilità di eseguire test. La prima consegna deve essere l'analisi e la proposta, non una riorganizzazione già eseguita. Il responsabile decide struttura, cancellazioni e pubblicazione.
