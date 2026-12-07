# Sistema di Gestione delle Spese Personali e del Budget

Progetto Finale di Programmazione – **Fondamenti di Informatica**  
**Corso di Laurea:** Ingegneria Informatica e Intelligenza Artificiale (L-8) – Università Telematica San Raffaele Roma  
**Studente:** Antonio Ciracì  
**Matricola:** 0082600155  

---

## Descrizione del Progetto

Applicazione da console (interfaccia testuale) sviluppata in **Python** e **SQLite** per la gestione delle spese personali e del budget mensile di un singolo utente.

Il sistema consente di:
- **Gestire le categorie di spesa** (verifica di campo non vuoto e controllo duplicati).
- **Registrare nuove spese giornaliere** con data (`YYYY-MM-DD`), importo validato (`> 0`), categoria esistente e descrizione facoltativa.
- **Definire o aggiornare budget mensili** (`YYYY-MM`) per singola categoria con validazione dell'importo (`> 0`).
- **Consultare report riepilogativi** generati tramite query SQL:
  1. Totale delle spese raggruppate per categoria.
  2. Confronto spese mensili vs budget (con stato `Nel budget` o `SUPERAMENTO BUDGET`).
  3. Elenco completo delle spese ordinate cronologicamente per data.

---

## Struttura del Repository

```text
PersonalExpenseSystem/
├── src/
│   └── main.py            # Codice sorgente Python dell'applicazione console
├── sql/
│   └── database.sql       # Script SQL di creazione tabelle, vincoli e dati di esempio
├── demo/
│   └── demo_video.mp4     # Video dimostrativo del funzionamento del programma
└── README.md              # Documentazione e istruzioni di esecuzione
```

---

## Requisiti per l'Esecuzione

- **Interprete necessario:** Python 3.x (consigliato Python 3.8 o superiore).
- **Librerie utilizzate:** `sqlite3` (inclusa nella libreria standard di Python).
- **Dipendenze esterne:** nessuna libreria aggiuntiva da installare.

Per verificare che Python sia installato correttamente sul sistema, eseguire da terminale:

```bash
python --version
```
*(Su macOS o Linux potrebbe essere necessario usare `python3 --version`.)*

---

## Istruzioni Dettagliate per l'Esecuzione

### 1. Compilazione
Python è un linguaggio interpretato, pertanto **non è richiesta alcuna fase di compilazione**.

### 2. Preparazione
Scaricare o clonare il repository sul proprio computer e aprire un terminale (Prompt dei comandi / PowerShell su Windows, Terminale su macOS/Linux) posizionandosi nella cartella principale del progetto:

```bash
cd PersonalExpenseSystem
```

### 3. Avvio del Programma
Eseguire il programma con il seguente comando esatto:

- **Windows:**
```bash
python src/main.py
```

- **macOS / Linux:**
```bash
python3 src/main.py
```

All'avvio il programma crea automaticamente il file di database `spese.db` (se non già presente), attiva i vincoli di integrità referenziale (`PRAGMA foreign_keys = ON;`), inizializza le tabelle `Categorie`, `Spese` e `Budget`, inserisce le categorie di base (`Alimentari`, `Trasporti`) e mostra il Menu Principale interattivo.

### 4. Utilizzo dello Script SQL Standalone (Opzionale)
Lo script `sql/database.sql` contiene le istruzioni complete di creazione delle tabelle, tutti i vincoli di integrità (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `UNIQUE`, `NOT NULL`) e i dati di esempio. Per inizializzare un database direttamente da riga di comando SQLite:

```bash
sqlite3 spese.db < sql/database.sql
```

---

## Menu Principale

Una volta avviata l'applicazione, navigare inserendo il numero corrispondente all'operazione desiderata:

```text
SISTEMA SPESE PERSONALI
1. Gestione Categorie
2. Inserisci Spesa
3. Definisci Budget Mensile
4. Visualizza Report
5. Esci
```