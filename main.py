# ELABORATO FONDAMENTI DI INFORMATICA - ANTONIO CIRACI'
# SISTEMA DI GESTIONE DELLE SPESE PERSONALI E DEL BUDGET (Python + SQLite)

import sqlite3

# ------------------------------------------------------------
# 1. APERTURA DATABASE E CREAZIONE TABELLE (con i 5 vincoli)
# ------------------------------------------------------------
conn = sqlite3.connect("spese.db")
conn.execute("PRAGMA foreign_keys = ON;")

conn.execute("""
CREATE TABLE IF NOT EXISTS Categorie (
    nome TEXT PRIMARY KEY NOT NULL
);
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS Spese (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo > 0),
    categoria TEXT NOT NULL,
    descrizione TEXT,
    FOREIGN KEY (categoria) REFERENCES Categorie(nome)
);
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS Budget (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mese TEXT NOT NULL,
    categoria TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo > 0),
    UNIQUE (mese, categoria),
    FOREIGN KEY (categoria) REFERENCES Categorie(nome)
);
""")

# Categorie gia' presenti all'avvio
conn.execute("INSERT OR IGNORE INTO Categorie (nome) VALUES ('Alimentari');")
conn.execute("INSERT OR IGNORE INTO Categorie (nome) VALUES ('Trasporti');")
conn.commit()

# ------------------------------------------------------------
# 2. MESSAGGIO DI BENVENUTO
# ------------------------------------------------------------
print("Benvenuto nel Sistema di Gestione delle Spese Personali!")

# ------------------------------------------------------------
# 3. MENU PRINCIPALE
# ------------------------------------------------------------
scelta = ""
while scelta != "5":
    print("")
    print("-------------------------")
    print("SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------------------")
    scelta = input("Inserisci la tua scelta: ")

    # ========================================================
    # MODULO 1: GESTIONE CATEGORIE
    # ========================================================
    if scelta == "1":
        nome = input("Inserisci nome della categoria: ")

        if nome == "":
            print("Errore: il nome della categoria non puo' essere vuoto.")
        else:
            # Controllo se la categoria esiste gia'
            esiste = False
            for riga in conn.execute("SELECT nome FROM Categorie WHERE nome = ?", (nome,)):
                esiste = True

            if esiste == True:
                print("La categoria esiste gia'.")
            else:
                conn.execute("INSERT INTO Categorie (nome) VALUES (?)", (nome,))
                conn.commit()
                print("Categoria inserita correttamente.")

    # ========================================================
    # MODULO 2: INSERIMENTO SPESA
    # ========================================================
    elif scelta == "2":
        data = input("Data (YYYY-MM-DD, es. 2026-01-15): ")
        try:
            importo = float(input("Importo: "))
        except ValueError:
            print("Errore: inserire numero valido")
            continue
        nome = input("Nome della categoria: ")
        descrizione = input("Descrizione: ")

        if importo <= 0:
            print("Errore: l'importo deve essere maggiore di zero.")
        else:
            # Controllo se la categoria esiste
            esiste = False
            for riga in conn.execute("SELECT nome FROM Categorie WHERE nome = ?", (nome,)):
                esiste = True

            if esiste == False:
                print("Errore: la categoria non esiste.")
            else:
                conn.execute(
                    "INSERT INTO Spese (data, importo, categoria, descrizione) VALUES (?, ?, ?, ?)",
                    (data, importo, nome, descrizione)
                )
                conn.commit()
                print("Spesa inserita correttamente.")

    # ========================================================
    # MODULO 3: BUDGET MENSILE
    # ========================================================
    elif scelta == "3":
        mese = input("Mese (YYYY-MM, es. 2026-01): ")
        nome = input("Inserisci nome della categoria: ")
        importo = float(input("Importo del budget: "))

        if importo <= 0:
            print("Errore: il budget deve essere maggiore di zero.")
        else:
            # Controllo se la categoria esiste
            esiste = False
            for riga in conn.execute("SELECT nome FROM Categorie WHERE nome = ?", (nome,)):
                esiste = True

            if esiste == False:
                print("Errore: la categoria non esiste.")
            else:
                # Controllo se esiste gia' un budget per quel mese e categoria
                esiste_budget = False
                for riga in conn.execute("SELECT id FROM Budget WHERE mese = ? AND categoria = ?", (mese, nome)):
                    esiste_budget = True

                if esiste_budget == False:
                    conn.execute(
                        "INSERT INTO Budget (mese, categoria, importo) VALUES (?, ?, ?)",
                        (mese, nome, importo)
                    )
                else:
                    conn.execute(
                        "UPDATE Budget SET importo = ? WHERE mese = ? AND categoria = ?",
                        (importo, mese, nome)
                    )

                conn.commit()
                print("Budget mensile salvato correttamente.")

    # ========================================================
    # MODULO 4: REPORT
    # ========================================================
    elif scelta == "4":
        sottoscelta = ""
        while sottoscelta != "4":
            print("")
            print("-------------------------")
            print("MENU REPORT")
            print("-------------------------")
            print("1. Totale spese per categoria")
            print("2. Spese mensili vs budget")
            print("3. Elenco completo delle spese ordinate per data")
            print("4. Ritorna al menu principale")
            print("-------------------------")
            sottoscelta = input("Inserisci la tua scelta: ")

            # ---------- REPORT 1: totale per categoria ----------
            if sottoscelta == "1":
                print("")
                print("Categoria.......Totale Speso")
                trovate = False
                for categoria, totale in conn.execute("SELECT categoria, SUM(importo) FROM Spese GROUP BY categoria"):
                    print(categoria + "......." + str(totale))
                    trovate = True

                if trovate == False:
                    print("Nessuna spesa registrata.")

            # ---------- REPORT 2: spese mensili vs budget ----------
            elif sottoscelta == "2":
                trovati = False
                for mese, categoria, budget in conn.execute("SELECT mese, categoria, importo FROM Budget"):
                    trovati = True

                    # Sommo le spese di quella categoria che iniziano con quel mese (es. '2026-01%')
                    speso = 0
                    for id_s, imp in conn.execute("SELECT id, importo FROM Spese WHERE categoria = ? AND data LIKE ?", (categoria, mese + "%")):
                        speso = speso + imp

                    if speso > budget:
                        stato = "SUPERAMENTO BUDGET"
                    else:
                        stato = "Nel budget"

                    print("")
                    print("Mese: " + mese)
                    print("Categoria: " + categoria)
                    print("Budget: " + str(budget))
                    print("Speso: " + str(speso))
                    print("Stato: " + stato)

                if trovati == False:
                    print("Nessun budget definito.")

            # ---------- REPORT 3: elenco spese ordinate ----------
            elif sottoscelta == "3":
                print("")
                print("Data | Categoria | Importo | Descrizione")
                print("--------------------------------------------------")
                trovate = False
                for data, categoria, importo, descrizione in conn.execute("SELECT data, categoria, importo, descrizione FROM Spese ORDER BY data ASC"):
                    print(data + " | " + categoria + " | " + str(importo) + " | " + descrizione)
                    trovate = True

                if trovate == False:
                    print("Nessuna spesa registrata.")

            elif sottoscelta == "4":
                print("Ritorno al menu principale.")
            else:
                print("Scelta non valida. Riprovare.")

    elif scelta == "5":
        print("Arrivederci!")

    else:
        print("Scelta non valida. Riprovare.")

# ------------------------------------------------------------
# 4. CHIUSURA DEL DATABASE
# ------------------------------------------------------------
conn.close()
