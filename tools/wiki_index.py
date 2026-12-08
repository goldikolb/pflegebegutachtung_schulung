#!/usr/bin/env python3
"""Baut index.md neu: den Katalog aller Wiki-Seiten.

Aufruf (im Projektordner):  python3 tools/wiki_index.py

Das Skript liest von jeder Seite die Kopfdaten `titel` und `kurz`.
Die KI liest index.md zuerst, wenn sie eine Frage beantwortet.
"""
from collections import defaultdict
from datetime import date

from wiki_common import ROOT, WIKI, seiten

BEREICHE = [
    ("grundlagen", "Grundlagen", "Begriffe, Instrument, Pflegegrade, Ablauf, Fristen, Antragsarten"),
    ("gutachten", "Das Gutachten", "Aufbau des Formulargutachtens von F 1 bis F 9"),
    ("module", "Die sechs Module", "Alle Kriterien mit Bewertung und Punkten"),
    ("kinder", "Kinder und Jugendliche", "Was bei Kindern anders ist"),
    ("widerspruch", "Widerspruch", "Verfahren, Anleitung, Checkliste, Schwellenwert-Effekt"),
    ("recht", "Recht: SGB XI und PNOG", "Begutachtungsrelevante Paragrafen und geplante Änderungen"),
    ("faelle", "Fälle", "Die Beispiel-Gutachten"),
    ("statistik", "Statistik", "Zahlen aus Berichten und Studien"),
    ("qualitaet", "Qualität und Verfahren", "Qualitätssicherung, Dienstleistung, Videobegutachtung"),
    ("urteile", "Urteile", "Katalog, Themenseiten und einzelne Entscheidungen"),
    ("quellen", "Quellen", "Steckbriefe der Rohquellen"),
    ("second-brain", "Second Brain", "Wie dieses Wiki funktioniert"),
]


def main():
    alle = seiten()
    gruppen = defaultdict(list)
    for name, (pfad, kopf, _) in alle.items():
        gruppen[pfad.parent.name].append((name, pfad, kopf))

    z = ["# Index – Wiki Pflegebegutachtung", ""]
    z.append(f"Stand: {date.today().isoformat()} · {len(alle)} Seiten · erzeugt mit `tools/wiki_index.py`")
    z.append("")
    z.append("Dieser Index ist der Einstieg ins Wiki. Die KI liest ihn zuerst und öffnet dann die passenden Seiten.")
    z.append("Das Regelwerk steht in [CLAUDE.md](CLAUDE.md), das Tagebuch in [log.md](log.md).")
    z.append("")
    bekannt = {b[0] for b in BEREICHE}
    bereiche = BEREICHE + [(o, o, "") for o in sorted(gruppen) if o not in bekannt]
    for ordner, titel, text in bereiche:
        eintraege = gruppen.get(ordner)
        if not eintraege:
            continue
        z.append(f"## {titel} ({len(eintraege)})")
        if text:
            z.append(f"*{text}*")
        z.append("")
        einzel = [e for e in eintraege if e[2].get("typ") == "urteil"]
        rest = [e for e in eintraege if e[2].get("typ") != "urteil"]
        for name, pfad, kopf in sorted(rest, key=lambda e: e[2].get("titel", e[0]).lower()):
            marke = " · PNOG" if kopf.get("pnog") == "ja" else ""
            z.append(f"- [[{name}|{kopf.get('titel', name)}]] – {kopf.get('kurz', '')}{marke}")
        if einzel:
            z.append("")
            z.append("### Einzelne Urteile")
            z.append("")
            z.append("| Datum | Gericht | Aktenzeichen | Ergebnis | Kernaussage |")
            z.append("|---|---|---|---|---|")
            for name, pfad, kopf in sorted(einzel, key=lambda e: e[2].get("datum", ""), reverse=True):
                kurz = kopf.get("kurz", "").replace("|", "/")
                z.append(f"| {kopf.get('datum', '')} | {kopf.get('gericht', '')} | "
                         f"[[{name}\\|{kopf.get('aktenzeichen', name)}]] | {kopf.get('ergebnis', '')} | {kurz} |")
        z.append("")
    (ROOT / "index.md").write_text("\n".join(z), encoding="utf-8")
    print(f"index.md geschrieben: {len(alle)} Seiten in {len([g for g in gruppen if gruppen[g]])} Bereichen")


if __name__ == "__main__":
    main()
