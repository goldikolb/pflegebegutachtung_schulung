#!/usr/bin/env python3
"""Baut aus raw/urteile/*.txt einen durchsuchbaren Katalog.

Ausgabe:
  wiki_pflegebegutachtung/urteile/urteile-katalog.md   (Tabelle fuer Obsidian)
  statistiken/urteile_katalog.csv                      (dieselben Daten als CSV)

Aufruf (im Projektordner):  python3 tools/urteile_katalog.py

Das Skript liest nur. Es veraendert keine Datei in raw/.
Die Schlagworte entstehen ueber einfache Wortsuche, nicht ueber KI.
"""
import csv
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "raw" / "urteile"
OUT_MD = ROOT / "wiki_pflegebegutachtung" / "urteile" / "urteile-katalog.md"
OUT_CSV = ROOT / "statistiken" / "urteile_katalog.csv"

# Schlagwort -> (Suchmuster, Mindestzahl Treffer)
TAGS = {
    "pflegegrad-einstufung": (r"gewichtete[nr]? Punkt|Gesamtpunkt|Begutachtungsinstrument", 2),
    "modul-1-mobilitaet": (r"Modul\s*1\b|Mobilität", 3),
    "modul-2-kognition": (r"Modul\s*2\b|kognitive[nr]? und kommunikative", 2),
    "modul-3-verhalten": (r"Modul\s*3\b|Verhaltensweisen und psychische", 2),
    "modul-4-selbstversorgung": (r"Modul\s*4\b|Selbstversorgung", 3),
    "modul-5-therapie": (r"Modul\s*5\b|krankheits- oder therapiebedingte", 2),
    "modul-6-alltag": (r"Modul\s*6\b|Gestaltung des Alltagslebens", 2),
    "kinder": (r"\bKind(es|er|ern)?\b|altersentsprechend|Jugendliche", 4),
    "rueckstufung-aufhebung": (r"§\s*48\s*(Abs\.\s*\d\s*)?SGB\s*X|Herabstufung|Rückstufung|wesentliche Änderung", 2),
    "hoeherstufung": (r"Höherstufung", 2),
    "fristen-verzoegerung": (r"§\s*18c|§\s*18\s*Abs\.\s*3b|70\s*(Euro|EUR|€)|Fristüberschreitung", 2),
    "besondere-bedarfskonstellation": (r"besondere[nr]? Bedarfskonstellation|Gebrauchsunfähigkeit beider Arme", 1),
    "altrecht-pflegestufe": (r"Pflegestufe", 5),
    "ueberleitung-2017": (r"§\s*140\s*(Abs\.\s*\d\s*)?SGB\s*XI|Überleitung", 2),
    "gutachten-beweiswuerdigung": (r"§\s*109\s*SGG|Sachverständigengutachten|Beweiswürdigung", 3),
    "begutachtungsart": (r"Aktenlage|Telefoninterview|Videotelefonie|Hausbesuch", 3),
    "private-pflegeversicherung": (r"MEDICPROOF|Medicproof|private[nr]? Pflege(pflicht)?versicherung|MB/PPV", 2),
    "entlastungsbetrag": (r"Entlastungsbetrag|§\s*45b", 3),
    "verhinderungs-kurzzeitpflege": (r"Verhinderungspflege|Kurzzeitpflege", 3),
    "hilfsmittel-wohnumfeld": (r"Pflegehilfsmittel|wohnumfeldverbessernde|§\s*40\s*Abs\.\s*4", 3),
    "wohngruppe": (r"Wohngruppenzuschlag|§\s*38a", 2),
    "pflegeperson-rente": (r"§\s*44\s*SGB\s*XI|Rentenversicherungspflicht|nicht erwerbsmäßig", 2),
    "pflegegeld": (r"Pflegegeld", 5),
    "stationaer-heim": (r"vollstationär|Heimentgelt|Pflegesatz|Eigenanteil", 4),
}
# Schlagworte, die fuer die Schulung (Begutachtung) zaehlen
KERN = {
    "pflegegrad-einstufung", "modul-1-mobilitaet", "modul-2-kognition",
    "modul-3-verhalten", "modul-4-selbstversorgung", "modul-5-therapie",
    "modul-6-alltag", "kinder", "rueckstufung-aufhebung", "hoeherstufung",
    "fristen-verzoegerung", "besondere-bedarfskonstellation",
    "gutachten-beweiswuerdigung", "begutachtungsart",
}


def abschnitt(text, start, stops, limit):
    """Text nach der Zeile `start` bis zur naechsten Zeile aus `stops`."""
    m = re.search(rf"^{start}\s*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    ende = len(rest)
    for s in stops:
        n = re.search(rf"^{s}\s*$", rest, re.M)
        if n:
            ende = min(ende, n.start())
    kurz = re.sub(r"\s+", " ", rest[:ende]).strip()
    return kurz[:limit] + ("…" if len(kurz) > limit else "")


def lies(pfad):
    text = pfad.read_text(encoding="utf-8", errors="replace")
    kopf = [t.strip() for t in text.split("\n", 1)[0].split("|")]
    kopf += [""] * (4 - len(kopf))
    gericht, datum, art, az = kopf[:4]
    url = ""
    m = re.search(r"^https?://\S+", text, re.M)
    if m:
        url = m.group(0)
    tags = []
    for tag, (muster, minimum) in TAGS.items():
        if len(re.findall(muster, text)) >= minimum:
            tags.append(tag)
    stops = ["Tenor", "Tatbestand", "Gründe", "Entscheidungsgründe", "Verfahrensgang", "Leitsätze?", "Orientierungssatz"]
    leitsatz = abschnitt(text, "(Leitsätze?|Orientierungssatz)", stops, 400)
    tenor = abschnitt(text, "Tenor", stops, 260)
    kern = sum(1 for t in tags if t in KERN)
    return {
        "datei": pfad.name, "gericht": gericht, "datum": datum, "art": art,
        "aktenzeichen": az, "tags": tags, "kernpunkte": kern,
        "leitsatz": leitsatz, "tenor": tenor, "url": url,
        "zeichen": len(text),
    }


def instanz(gericht):
    g = gericht.lower()
    if "bundessozialgericht" in g or g.startswith("bsg"):
        return "BSG"
    if "landessozialgericht" in g or g.startswith("lsg"):
        return "LSG"
    if "sozialgericht" in g or g.startswith("sg"):
        return "SG"
    return "Sonstige"


def zelle(s):
    return s.replace("|", "/").replace("\n", " ")


def ausgewertet():
    """Datei in raw/urteile -> Name der Wiki-Seite, falls schon ausgewertet."""
    karte = {}
    for seite in OUT_MD.parent.glob("urteil-*.md"):
        m = re.search(r"^datei:\s*\S*?([0-9a-f]+\.txt)", seite.read_text(encoding="utf-8"), re.M)
        if m:
            karte[m.group(1)] = seite.stem
    return karte


def main():
    daten = sorted((lies(p) for p in sorted(SRC.glob("*.txt"))),
                   key=lambda d: (-d["kernpunkte"], d["datum"]), reverse=False)
    daten.sort(key=lambda d: d["datum"], reverse=True)
    daten.sort(key=lambda d: d["kernpunkte"], reverse=True)

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["datei", "gericht", "instanz", "datum", "art", "aktenzeichen",
                    "kernpunkte", "tags", "zeichen", "url", "leitsatz", "tenor"])
        for d in daten:
            w.writerow([d["datei"], d["gericht"], instanz(d["gericht"]), d["datum"], d["art"],
                        d["aktenzeichen"], d["kernpunkte"], ",".join(d["tags"]),
                        d["zeichen"], d["url"], d["leitsatz"], d["tenor"]])

    seiten = ausgewertet()
    tagzahl = Counter(t for d in daten for t in d["tags"])
    inst = Counter(instanz(d["gericht"]) for d in daten)
    jahre = Counter(d["datum"][:4] for d in daten)

    z = []
    z.append("---")
    z.append("typ: katalog")
    z.append("titel: Urteile-Katalog")
    z.append("kurz: Alle Entscheidungen aus raw/urteile mit Gericht, Datum, Aktenzeichen und automatisch vergebenen Schlagworten.")
    z.append(f"stand: {date.today().isoformat()}")
    z.append("quellen: [raw/urteile]")
    z.append("erzeugt_von: tools/urteile_katalog.py")
    z.append("tags: [urteile, katalog]")
    z.append("---")
    z.append("# Urteile-Katalog")
    z.append("")
    z.append(f"Dieser Katalog listet alle **{len(daten)} Entscheidungen** aus `raw/urteile/`. "
             "Ein Skript erzeugt ihn (`tools/urteile_katalog.py`). Bitte nicht von Hand ändern.")
    z.append("")
    z.append("- Die Schlagworte entstehen über eine einfache Wortsuche. Sie sind ein Wegweiser, kein Urteil über den Inhalt.")
    z.append("- **Kern** zählt, wie viele Schlagworte zur Begutachtung passen. Hohe Werte stehen oben.")
    z.append("- Themenseiten mit gelesenen und ausgewerteten Urteilen: [[urteile-uebersicht]].")
    z.append("")
    z.append("## Überblick")
    z.append("")
    z.append("| Instanz | Anzahl |")
    z.append("|---|---|")
    for k in ["BSG", "LSG", "SG", "Sonstige"]:
        if inst.get(k):
            z.append(f"| {k} | {inst[k]} |")
    z.append("")
    z.append("Jahre: " + ", ".join(f"{j} ({n})" for j, n in sorted(jahre.items())))
    z.append("")
    z.append("| Schlagwort | Urteile |")
    z.append("|---|---|")
    for t, n in tagzahl.most_common():
        z.append(f"| `{t}` | {n} |")
    z.append("")
    z.append("## Alle Entscheidungen")
    z.append("")
    z.append(f"**{len(seiten)}** Entscheidungen sind bereits gelesen und haben eine eigene Wiki-Seite (Spalte „Wiki“).")
    z.append("")
    z.append("| Kern | Datum | Gericht | Aktenzeichen | Art | Wiki | Schlagworte | Datei |")
    z.append("|---|---|---|---|---|---|---|---|")
    for d in daten:
        tags = " ".join(f"`{t}`" for t in d["tags"]) or "–"
        z.append(f"| {d['kernpunkte']} | {d['datum']} | {zelle(d['gericht'])} | {zelle(d['aktenzeichen'])} | "
                 f"{zelle(d['art'])} | {('[[' + seiten[d['datei']] + ']]') if d['datei'] in seiten else '–'} | {tags} | [{d['datei']}](../../raw/urteile/{d['datei']}) |")
    z.append("")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(z), encoding="utf-8")
    print(f"{len(daten)} Urteile -> {OUT_MD.relative_to(ROOT)} und {OUT_CSV.relative_to(ROOT)}")
    print("Instanzen:", dict(inst))
    print("Kernpunkte:", dict(sorted(Counter(d['kernpunkte'] for d in daten).items())))
    for t, n in tagzahl.most_common():
        print(f"  {n:4d}  {t}")


if __name__ == "__main__":
    main()
