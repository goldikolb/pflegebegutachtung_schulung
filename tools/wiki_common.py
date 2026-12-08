"""Gemeinsame Helfer fuer die Wiki-Skripte (ohne Zusatzpakete)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki_pflegebegutachtung"

LINK = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")


def kopfdaten(text):
    """Liest den YAML-Kopf einer Seite als einfaches Woerterbuch."""
    if not text.startswith("---"):
        return {}
    ende = text.find("\n---", 3)
    if ende < 0:
        return {}
    daten = {}
    for zeile in text[3:ende].splitlines():
        if ":" not in zeile or zeile.startswith((" ", "-", "#")):
            continue
        k, v = zeile.split(":", 1)
        v = v.split(" #")[0].strip().strip('"').strip("'")
        daten[k.strip()] = v
    return daten


def seiten():
    """Alle Wiki-Seiten: Dateiname ohne Endung -> (Pfad, Kopfdaten, Text)."""
    ergebnis = {}
    for pfad in sorted(WIKI.rglob("*.md")):
        text = pfad.read_text(encoding="utf-8", errors="replace")
        ergebnis.setdefault(pfad.stem, (pfad, kopfdaten(text), text))
    return ergebnis


def links(text):
    """Alle [[Link]]-Ziele einer Seite (ohne Code-Bloecke)."""
    ohne_code = re.sub(r"```.*?```", "", text, flags=re.S)
    ohne_code = re.sub(r"`[^`\n]*`", "", ohne_code)
    # In Tabellen wird der Trennstrich als \| geschrieben: [[seite\|Text]]
    return {z.strip().rstrip("\\").strip() for z in LINK.findall(ohne_code)}
