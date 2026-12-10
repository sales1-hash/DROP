# Piano fiere dicembre 2026 – aprile 2027

Piano di lavoro commerciale di ED EXPO per le fiere in Italia, Germania, Francia e Spagna
tra dicembre 2026 e aprile 2027: **229 fiere**, di cui 177 nuove e 52 già presenti
nell'elenco "ED EXPO — Fiere v13".

Ricostruisce il file Excel `ED_EXPO_Piano_fiere_dic2026-apr2027.xlsx` creato il 9 novembre 2026,
che non era stato salvato. I dati sono gli stessi; le priorità sono ricalcolate.

## File

| File | Contenuto |
|---|---|
| [`fiere_b2b.csv`](fiere_b2b.csv) | Foglio 1: 92 fiere B2B grandi, in ordine di priorità |
| [`fiere_piccole_b2c.csv`](fiere_piccole_b2c.csv) | Foglio 2: 137 fiere piccole, aperte al pubblico (B2C) o miste, in ordine di priorità |
| [`dati/calendario_fiere.csv`](dati/calendario_fiere.csv) | Elenco completo delle 229 fiere, senza priorità: è la fonte da cui si generano i due fogli |
| [`ricalcola_priorita.py`](ricalcola_priorita.py) | Script che ricalcola giorni, finestra e ordine rispetto a una data |

I CSV sono in UTF-8 con la virgola come separatore. Per aprirli in Excel: **Dati → Da testo/CSV**,
origine file "65001: Unicode (UTF-8)", delimitatore "Virgola". Su GitHub si leggono già come tabella.

## Criteri di priorità

Le fiere sono ordinate così:

1. **Finestra commerciale**, cioè l'urgenza, in base ai giorni che mancano all'apertura;
2. **Area geografica**: Italia, poi Germania, Francia, Spagna;
3. **Data di inizio**.

| Finestra | Giorni all'apertura | Cosa fare |
|---|---|---|
| **URGENTE** | 40–75 | Contattare subito gli espositori |
| **Alta** | 76–110 | Contattare entro la data in colonna "Contattare entro" |
| **Media** | oltre 110 | Pianificare il contatto entro la data in "Contattare entro" |
| **Tardi** | 0–39 | Solo stand a noleggio o richieste urgenti |
| **Già iniziata o conclusa** | meno di 0 | Fuori finestra per questa stagione |

"Contattare entro" è la data di inizio meno 75 giorni, cioè l'ultimo giorno utile per restare
nella finestra URGENTE; se è già passata, vale "subito".

Il file originale del 9/11 usava le diciture "entro novembre" (Alta) ed "entro dicembre" (Media);
ora la scadenza è la data in colonna, così il criterio resta valido a ogni ricalcolo.

## Altre colonne

- **Categoria**: B2B grande, B2B piccola, B2C, Mista.
- **Affidabilità date**: "Confermata / fonte affidabile", "Da confermare" (fonte aggregatore o stampa)
  oppure "Da verificare" (date non ancora pubblicate). Nei casi "Da…" controllare il sito ufficiale
  prima di proporre lo stand. Le fiere già in elenco v13 riportano "Già in elenco v13".
- **Stato lavorazione**: Da contattare, Contattato, In trattativa, Preventivo inviato,
  Chiuso vinto, Chiuso perso, Non interessa.
- **Aziende contattate**, **Preventivi inviati**, **Note commerciali**: da compilare.

## Ricalcolare le priorità

```bash
cd piano-fiere
python3 ricalcola_priorita.py                   # rispetto a oggi
python3 ricalcola_priorita.py --oggi 2027-01-15 # rispetto a un'altra data
```

Lo script richiede solo Python 3, senza librerie da installare. Riscrive i due CSV e **conserva**
quanto già compilato in Stato lavorazione, Aziende contattate, Preventivi inviati e Note commerciali
(abbinando le righe per nome fiera). Per aggiungere o correggere una fiera, modificare
`dati/calendario_fiere.csv` e rilanciare lo script.

## Situazione al 10/12/2026

| Foglio | URGENTE | Alta | Media | Tardi | Già iniziata | Totale |
|---|---|---|---|---|---|---|
| Fiere B2B | 45 | 21 | 16 | 7 | 3 | 92 |
| Fiere piccole e B2C | 45 | 49 | 22 | 15 | 6 | 137 |
