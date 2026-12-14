# HomePage2026 — architettura e convenzioni

Stato di riferimento: 14 dicembre 2026. Fonte: snapshot locale del repository,
documenti del restauro estivo e operazioni di chiusura del semestre e del PCM 2026.

## 1. Tre ambienti, tre responsabilità

| Ambiente | Ruolo |
|---|---|
| GitHub, repository `Xamog68/HomePage2026`, branch `nuovo-sito` | Sorgenti e dati del sito; copia di lavoro in `~/Projects/HomePage2026` |
| UniPi, `public_html/ArchivioDidattico` | Magazzino canonico dei media pubblicati |
| OneDrive | Archivio di lavoro e archivio completo di media e sorgenti originali |

Non si mettono AVI, Camrec, Jnt o interi book nel repository del sito. La
pubblicazione dei sorgenti via Git e quella dei media via SSH/SCP sono operazioni
separate. Non si presume che un push trasferisca i media.

## 2. Struttura del sito

- `nuova-home.html`, `didattica.html`, `AD_Index.html`, `AD_Corsi.html`: ingresso e navigazione.
- `AD_Index_Videolezioni.html` e `AD_Index_<famiglia>.html`: indici e schede delle edizioni.
- `AD_VideoLez_<sigla>.html`: pagina di corso; `js/corsi/<sigla>.js`: dati della pagina.
- `css/stile.css`: grafica comune; `js/config-media.js`: radici URL;
  `js/sito.js`: generazione schede, documenti, lezioni, testi e licenza.
- `js/analytics.js`: GA4; vedi [analytics](documentazione/analytics.md).
- `precorso-materiali/`: materiali e test interattivi indipendenti dall'indice delle videolezioni.
- `fossili/`: sorgenti storici non da prendere come modello per nuovo codice.
- `documentazione/`, `strumenti/`: documenti, inventari e manutenzione.

Le pagine usano `header`, breadcrumb con `class="breadcrumb"`, `main`,
`details.sezione-corso`, `contenuto-sezione` e `footer#licenza-sito`. I contenitori
`scheda-corso`, `avviso-corso`, `documenti-<sezione>` e `tabella-lezioni`
sono popolati dal motore comune su `DOMContentLoaded`. Non duplicare la tabella
nel singolo HTML. Il modello aggiornato è `modello-pagina-corso.html`; partire
anche da una pagina recente della stessa famiglia. Le sezioni facoltative si
possono omettere: il motore ignora i documenti senza contenitore corrispondente.

## 3. Contratto dei dati dei corsi

Esempio (PCM 2026):

```js
var NomeCorso = "Precorso di Matematica - 2026";
var ArchivioCorso = "Precorsi/PCM_26";
var PrefissoFile = "PCM_26_L";
var CifreNumeroLezione = 2;
var SchedaCorso = { nome: "Precorso di Matematica", annoAccademico: "2026" };
var DocumentiCorso = [
  { sezione: "book", file: "PCM_26_Book.pdf",
    titolo: "Stampato integrale delle lezioni" }
];
var Lezioni = new Array();
Lezioni[1] = ["1", "14/09/2026", "14:00", "15:00", "Argomento della lezione"];
```

`Lezioni[0]` non è usata; posizioni vuote sono ammesse. I campi sono numero
logico (stringa), data, ora iniziale, ora finale, argomento, flag AVI e flag PDF.
Il marcatore `"m"` in posizione 5 o 6 segnala l'assenza del relativo media;
non confondere il flag di un formato con quello dell'altro. Le stringhe vuote
mantengono le posizioni. Le opzioni `MostraOrariLezioni = false` e
`MostraVideoLezioni = false` nascondono colonne, non cambiano la struttura.
Quest'ultima è usata per AM2_21 (PDF-only).

La larghezza dei numeri nei file è `CifreNumeroLezione` (default 3); nei
precorsi moderni è 2, Freiberg 2017 usa 1. Non dedurre il prefisso dal solo
nome del JS: per Sant'Anna il JS `SAnna_12.js` usa `SAnna/SA_12` e `SA_12_L`.
Non uniformare automaticamente eccezioni storiche, file aggregati o materiali
extra. I JS sono la fonte corrente degli argomenti, non i blocchi commentati.

I documenti hanno `sezione`, `file`, `titolo` e facoltativamente `nota`.
Il valore `file` è normalmente il nome semplice; i documenti del corso sono
sotto `Documenti/`. I materiali generali storici possono avere link espliciti.

## 4. Magazzino pubblico e compatibilità

Radice pubblica: `https://pagine.dm.unipi.it/gobbino/ArchivioDidattico/`.
Struttura canonica:

```text
Famiglia/Corso/
  Avi/Corso_Lnn.avi
  Pdf/Corso_Lnn.pdf
  Documenti/Corso_Book.pdf
  Ricevimento/  (solo dove necessario)
```

Le estensioni sono minuscole; directory 755, file pubblicati 644.
Il motore costruisce i link lezioni con `MEDIA.archivioDidattico + ArchivioCorso
+ "/Avi/"` (o `"/Pdf/"`) + `PrefissoFile` + numero con padding + estensione.
Il 14 dicembre 2026 sono stati eliminati `Percorso` e il fallback delle lezioni
nei JS attivi, insieme al vecchio controllo preliminare. Tutti i 45 corsi dello
snapshot hanno `ArchivioCorso` e `PrefissoFile`.

`Tablet/` rimane uno strato di compatibilità con i vecchi URL (symlink/redirect).
Non rimuoverlo. `MEDIA.lezioni` resta in `config-media.js` per `PercorsoRicevimento`
di AM1_09. Anche alcune pagine storiche (AM12_07, AM12_08, AM2_07, SAnna_15)
contengono link statici a Tablet: non sono coinvolte dalla bonifica delle
videolezioni dinamiche. Non cancellare i link storici senza verificare i target.
Per il razionale della scelta AVI, vedere `AD_Video.html`; niente MP4 di routine.

## 5. OneDrive: ciclo di vita

Radice attuale sul Mac: `~/Library/CloudStorage/OneDrive-UniversityofPisa`.
La configurazione degli strumenti Python è `strumenti/percorsi_locali.py`
(override con variabile `HOMEPAGE_ONEDRIVE`).

```text
Live/Corso/{Avi,Camrec,Jnt,Pdf,TeX}/
VideoLezioni/Corsi_Universitari/Famiglia/Corso/{Avi,Jnt,Pdf,TeX}/
Recording_Originali/Lezioni_Universitarie/Famiglia/Corso/*.camrec
```

I recording originali definitivi non hanno sottocartella Camrec; conservare
anche eventuali Camproj e varianti. Jnt e TeX restano nel primo archivio
(insieme ai prodotti didattici). Live è per corsi attivi: fine primo semestre
non significa fine corso. Al 14 dicembre AM1_27 resta in Live; PCM_26 è stato
archiviato nei due rami. Il server pubblico non contiene i sorgenti Camrec/Jnt.
Le cartelle placeholder dei recording storici non indicano perdita certa.

## 6. Inventari e metodo

`INVENTARIO-CORSI.md` è derivato dai dati del sito; `indici-book.csv` registra
verifiche dei PDF, non deduzioni dal nome. `INVENTARIO-LEZIONI.csv` è l'inventario
fisico per lezione (PDF, AVI, JNT, CAMREC, CAMPROJ, note); non è equivalente al
conteggio JS e richiede OneDrive. `SI` = presenza osservata, `NO` = assenza
classificata secondo le regole storiche, `?` = incerto, `--` = CAMPROJ non
necessario/documentato. Non trasformare assenze di file in certezze senza fonte.
Il generatore protegge le righe storiche, ammette nuove lezioni, consente
recuperi di sorgenti e blocca regressioni o cambiamenti non autorizzati.

Al 14 dicembre lo snapshot contiene 45 corsi e 2976 lezioni attive; l'inventario
fisico di agosto contiene 43 corsi e 2900 lezioni. Va aggiornato sul Mac, non
ricostruito supponendo la presenza dei file. Il restauro storico è descritto
nei documenti originali, preservati con i loro nomi; il vecchio TODO è
conservato in `documentazione/storico/`.
