#!/usr/bin/env python3
"""Ricalcola le priorità del piano fiere ED EXPO rispetto a una data.

Legge dati/calendario_fiere.csv (elenco completo delle fiere) e scrive:
  - fiere_b2b.csv              (categoria "B2B grande")
  - fiere_piccole_b2c.csv      (B2B piccola, B2C, Mista)

Le colonne di lavoro ("Stato lavorazione", "Aziende contattate",
"Preventivi inviati", "Note commerciali") già compilate nei CSV di uscita
vengono conservate: il ricalcolo aggiorna solo giorni, finestra e ordine.

Uso:
  python3 ricalcola_priorita.py               # priorità rispetto a oggi
  python3 ricalcola_priorita.py --oggi 2027-01-15
"""
import argparse
import csv
import datetime
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
SORGENTE = BASE / "dati" / "calendario_fiere.csv"
USCITE = {
    "fiere_b2b.csv": lambda cat: cat == "B2B grande",
    "fiere_piccole_b2c.csv": lambda cat: cat != "B2B grande",
}

# Ordine geografico dopo l'urgenza.
GEO = {"Italia": 1, "Germania": 2, "Francia": 3, "Spagna": 4}

# Finestre commerciali in giorni all'apertura (vedi README).
GIORNI_ANTICIPO_IDEALE = 75
FINESTRE = [
    # (nome, ordine, condizione)
    ("URGENTE: contattare subito", 0, lambda g: 40 <= g <= 75),
    ("Alta: contattare entro la data indicata", 1, lambda g: 76 <= g <= 110),
    ("Media: pianificare il contatto", 2, lambda g: g > 110),
    ("Tardi: solo urgenze/noleggio", 3, lambda g: 0 <= g < 40),
    ("Già iniziata o conclusa", 4, lambda g: g < 0),
]

COLONNE_LAVORO = ["Stato lavorazione", "Aziende contattate", "Preventivi inviati", "Note commerciali"]
INTESTAZIONE = [
    "Priorità", "Data inizio", "Giorni all'apertura", "Finestra commerciale", "Contattare entro",
    "Fiera", "Paese", "Città", "Settore", "Categoria", "Date", "Affidabilità date",
    *COLONNE_LAVORO, "Fonte", "Note ricerca", "Già in elenco v13",
]


def finestra(giorni):
    for nome, ordine, cond in FINESTRE:
        if cond(giorni):
            return nome, ordine
    raise ValueError(giorni)


def leggi_lavoro(percorso):
    """Valori già compilati nelle colonne di lavoro, per nome fiera."""
    if not percorso.exists():
        return {}
    with percorso.open(encoding="utf-8", newline="") as f:
        return {r["Fiera"]: {c: r.get(c, "") for c in COLONNE_LAVORO} for r in csv.DictReader(f)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--oggi", type=datetime.date.fromisoformat, default=datetime.date.today(),
                   help="data di riferimento AAAA-MM-GG (predefinita: oggi)")
    oggi = p.parse_args().oggi

    with SORGENTE.open(encoding="utf-8", newline="") as f:
        fiere = list(csv.DictReader(f))

    for nome_file, filtro in USCITE.items():
        uscita = BASE / nome_file
        lavoro = leggi_lavoro(uscita)
        righe = []
        for r in fiere:
            if not filtro(r["Categoria"]):
                continue
            inizio = datetime.date.fromisoformat(r["Data inizio"])
            giorni = (inizio - oggi).days
            nome_fin, ordine = finestra(giorni)
            entro = inizio - datetime.timedelta(days=GIORNI_ANTICIPO_IDEALE)
            gia = lavoro.get(r["Fiera"], {})
            righe.append((ordine, GEO.get(r["Paese"], 9), inizio, {
                "Data inizio": r["Data inizio"],
                "Giorni all'apertura": giorni,
                "Finestra commerciale": nome_fin,
                "Contattare entro": entro.isoformat() if entro >= oggi else "subito",
                "Fiera": r["Fiera"], "Paese": r["Paese"], "Città": r["Città"],
                "Settore": r["Settore"], "Categoria": r["Categoria"], "Date": r["Date"],
                "Affidabilità date": r["Affidabilità date"] or "Già in elenco v13",
                "Stato lavorazione": gia.get("Stato lavorazione") or "Da contattare",
                "Aziende contattate": gia.get("Aziende contattate", ""),
                "Preventivi inviati": gia.get("Preventivi inviati", ""),
                "Note commerciali": gia.get("Note commerciali", ""),
                "Fonte": r["Fonte"], "Note ricerca": r["Note"],
                "Già in elenco v13": "No (nuova)" if r["Stato"] == "NUOVA" else "Sì",
            }))
        righe.sort(key=lambda x: x[:3])
        with uscita.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=INTESTAZIONE)
            w.writeheader()
            for i, (*_, riga) in enumerate(righe, 1):
                w.writerow({"Priorità": i, **riga})
        conteggio = Counter(x[3]["Finestra commerciale"].split(":")[0] for x in righe)
        print(f"{nome_file}: {len(righe)} fiere al {oggi.isoformat()} -> {dict(conteggio)}")


if __name__ == "__main__":
    main()
