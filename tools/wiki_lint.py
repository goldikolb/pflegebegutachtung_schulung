#!/usr/bin/env python3
"""Prueft das Wiki auf formale Fehler ("Lint").

Aufruf (im Projektordner):  python3 tools/wiki_lint.py

Geprueft wird:
  1. Tote Links: [[ziel]] zeigt auf eine Seite, die es nicht gibt.
  2. Verwaiste Seiten: Keine andere Seite verlinkt hierher.
  3. Fehlende Kopfdaten: typ, titel, kurz, stand.
  4. Seiten ohne Abschnitt "Quellen" oder "Quelle".
  5. Doppelte Dateinamen in verschiedenen Ordnern.
  6. Vertrauliche Dateien, die verlinkt statt nur genannt werden.

Inhaltliche Widersprueche findet das Skript nicht. Dafuer liest die KI die Seiten.
"""
import re
import sys
from collections import defaultdict

from wiki_common import WIKI, links, seiten

PFLICHT = ["typ", "titel", "kurz", "stand"]
OHNE_ELTERN_OK = {"urteile-katalog"}


def main():
    alle = seiten()
    namen = defaultdict(list)
    for pfad in WIKI.rglob("*.md"):
        namen[pfad.stem].append(pfad)

    tot = defaultdict(set)
    eingehend = defaultdict(set)
    ohne_kopf, ohne_quelle, vertraulich = [], [], []

    for name, (pfad, kopf, text) in alle.items():
        for ziel in links(text):
            if ziel in alle:
                if ziel != name:
                    eingehend[ziel].add(name)
            else:
                tot[ziel].add(name)
        fehlt = [k for k in PFLICHT if not kopf.get(k)]
        if fehlt:
            ohne_kopf.append((name, fehlt))
        if kopf.get("typ") not in ("katalog", "meta") and not re.search(r"^##\s+Quellen?\b", text, re.M):
            ohne_quelle.append(name)
        if re.search(r"\]\([^)]*raw/(secret|dummy_gutachten)/", text):
            vertraulich.append(name)

    waisen = sorted(n for n in alle if not eingehend[n] and n not in OHNE_ELTERN_OK)
    doppelt = {n: p for n, p in namen.items() if len(p) > 1}

    print(f"Wiki-Prüfung: {len(alle)} Seiten\n")

    def block(titel, zeilen):
        print(f"{titel}: {len(zeilen)}")
        for zeile in zeilen[:60]:
            print("   ", zeile)
        if len(zeilen) > 60:
            print(f"    … und {len(zeilen) - 60} weitere")
        print()

    block("1. Tote Links", [f"[[{z}]]  <- {', '.join(sorted(v)[:4])}{' …' if len(v) > 4 else ''}"
                            for z, v in sorted(tot.items())])
    block("2. Verwaiste Seiten", waisen)
    block("3. Fehlende Kopfdaten", [f"{n}: {', '.join(f)}" for n, f in ohne_kopf])
    block("4. Ohne Abschnitt 'Quellen'", ohne_quelle)
    block("5. Doppelte Dateinamen", [f"{n}: {', '.join(str(p.relative_to(WIKI)) for p in ps)}"
                                     for n, ps in doppelt.items()])
    block("6. Vertrauliche Datei verlinkt", vertraulich)

    fehler = len(tot) + len(ohne_kopf) + len(doppelt) + len(vertraulich)
    print("Ergebnis:", "alles in Ordnung" if fehler == 0 else f"{fehler} Punkte zu beheben")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
