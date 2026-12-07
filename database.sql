-- ELABORATO FONDAMENTI DI INFORMATICA - ANTONIO CIRACI' MATRICOLA 0082600155
-- SISTEMA DI GESTIONE DELLE SPESE PERSONALI E DEL BUDGET
-- File: database.sql

-- Attiva il controllo delle chiavi esterne (FOREIGN KEY)
PRAGMA foreign_keys = ON;

-- ------------------------------------------------------------
-- 1. CREAZIONE DELLE TABELLE
--    Vincoli presenti: PRIMARY KEY, NOT NULL, CHECK, UNIQUE, FOREIGN KEY
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS Categorie (
    nome TEXT PRIMARY KEY NOT NULL
);

CREATE TABLE IF NOT EXISTS Spese (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo > 0),
    categoria TEXT NOT NULL,
    descrizione TEXT,
    FOREIGN KEY (categoria) REFERENCES Categorie(nome)
);

CREATE TABLE IF NOT EXISTS Budget (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mese TEXT NOT NULL,
    categoria TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo > 0),
    UNIQUE (mese, categoria),
    FOREIGN KEY (categoria) REFERENCES Categorie(nome)
);

-- ------------------------------------------------------------
-- 2. INSERIMENTO DATI DI ESEMPIO
-- ------------------------------------------------------------

-- Categorie
INSERT OR IGNORE INTO Categorie (nome) VALUES ('Alimentari');
INSERT OR IGNORE INTO Categorie (nome) VALUES ('Trasporti');

-- Spese
INSERT INTO Spese (data, importo, categoria, descrizione)
VALUES ('2026-01-10', 45.50, 'Alimentari', 'Spesa supermercato');

INSERT INTO Spese (data, importo, categoria, descrizione)
VALUES ('2026-01-12', 20.00, 'Trasporti', 'Benzina');

-- Budget mensile
INSERT OR IGNORE INTO Budget (mese, categoria, importo)
VALUES ('2026-01', 'Alimentari', 100.00);
