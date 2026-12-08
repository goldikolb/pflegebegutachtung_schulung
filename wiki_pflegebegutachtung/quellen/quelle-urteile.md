---
typ: quelle
titel: Quelle – Urteilssammlung (raw/urteile)
kurz: Steckbrief der 274 Gerichtsentscheidungen in raw/urteile – Umfang, Format, Herkunft, Erschließung per Katalog und Einzelseiten, Grenzen.
stand: 2026-12-07
quellen: [raw/urteile/, statistiken/urteile_katalog.csv, tools/urteile_katalog.py]
tags: [quelle, urteile, rechtsprechung, recht]
pnog: nein
---

# Quelle – Urteilssammlung (raw/urteile)

## Kurz gesagt

Im Ordner `raw/urteile/` liegen 274 Entscheidungen von Sozialgerichten, Landessozialgerichten und dem Bundessozialgericht zur Pflegeversicherung aus den Jahren 2017 bis 2026. Jede Entscheidung ist eine Textdatei. Ein Skript baut daraus einen Katalog mit Schlagworten. 73 Entscheidungen sind gelesen und haben eine eigene Wiki-Seite; die übrigen sind nur über den Katalog auffindbar.

## Steckbrief

| Merkmal | Angabe |
|---|---|
| Inhalt | Urteile, Beschlüsse und Gerichtsbescheide zum SGB XI (Pflegegrad, Module, Verfahren, Leistungen) |
| Ort im Projekt | `raw/urteile/` |
| Anzahl | 274 Dateien, 274 verschiedene Aktenzeichen (`statistiken/urteile_katalog.csv`) |
| Zeitraum | Entscheidungen vom 25.01.2017 bis 28.10.2026 (Spalte `datum` im Katalog) |
| Dateiformat | Text (`.txt`), Dateiname ist eine Zeichenfolge ohne Bedeutung, z. B. `255bff7e5250724e.txt` |
| Umfang | zusammen rund 7,4 MB; je Datei etwa 2.200 bis 156.000 Zeichen, im Mittel rund 25.800 (Spalte `zeichen`) |
| Kürzel im Wiki | Gericht, Datum, Aktenzeichen, Randnummer, z. B. `LSG MV, L 6 P 5/21, Rn. 43` |
| Vertraulichkeit | öffentlich (veröffentlichte Gerichtsentscheidungen) |
| Maßgeblichkeit | ergänzt BRi und SGB XI. Urteile von SG und LSG binden andere Gerichte nicht ([[urteile-pflegegrad-und-module]]) |

## Verteilung

### Nach Instanz

| Instanz | Anzahl | davon mit Einzelseite im Wiki |
|---|---|---|
| BSG (Bundessozialgericht) | 25 | 25 |
| LSG (Landessozialgerichte) | 173 | 31 |
| SG (Sozialgerichte) | 76 | 17 |
| **Summe** | **274** | **73** |

Quelle der Anzahlen: `statistiken/urteile_katalog.csv` (Spalte `instanz`) und die Kopfdaten `instanz` der Einzelseiten in `urteile/`.

### Nach Jahr der Entscheidung

| Jahr | BSG | LSG | SG | Summe |
|---|---|---|---|---|
| 2017 | 8 | 19 | 10 | 37 |
| 2018 | 0 | 11 | 4 | 15 |
| 2019 | 1 | 8 | 5 | 14 |
| 2020 | 1 | 15 | 6 | 22 |
| 2021 | 0 | 14 | 14 | 28 |
| 2022 | 1 | 24 | 5 | 30 |
| 2023 | 4 | 15 | 8 | 27 |
| 2024 | 8 | 20 | 14 | 42 |
| 2025 | 1 | 32 | 8 | 41 |
| 2026 | 1 | 15 | 2 | 18 |
| **Summe** | **25** | **173** | **76** | **274** |

### Nach Art der Entscheidung

| Art (erste Zeile der Datei) | Anzahl |
|---|---|
| Urteil | 188 |
| Beschluss | 58 |
| Gerichtsbescheid | 23 |
| Endurteil | 4 |
| Teilurteil | 1 |

Am häufigsten vertreten sind das LSG Nordrhein-Westfalen (40 Dateien unter dem Namen „Landessozialgericht NRW“), das Hessische LSG (27) und das LSG Mecklenburg-Vorpommern (24) (Spalte `gericht`).

> [!warning] Gerichtsnamen uneinheitlich
> Dasselbe Gericht steht in der ersten Zeile teils ausgeschrieben, teils abgekürzt (z. B. „Landessozialgericht Hamburg“ und „LSG Hamburg“). Wer im Katalog nach einem Gericht filtert, sollte beide Schreibweisen suchen.

## Aufbau einer Datei

Jede Datei hat einen festen Kopf, danach folgt der Entscheidungstext:

```
Landessozialgericht Mecklenburg-Vorpommern | 2024-09-05 | Urteil | L 6 P 5/21
Quellenstatus: Offene Zweitquelle
Quellen:
https://de.openlegaldata.io/case/lsgmv-2024-09-05-l-6-p-521

--- Entscheidungstext ---
```

(Kopf der Datei `raw/urteile/255bff7e5250724e.txt`)

- **Erste Zeile:** Gericht | Datum (JJJJ-MM-TT) | Art | Aktenzeichen. Aus dieser Zeile werden Aktenzeichen und Datum für das Wiki übernommen, nie aus dem Gedächtnis (Regel in `CLAUDE.md`, Abschnitt 6).
- **Quellenstatus:** 259 Dateien tragen „Offene Zweitquelle“, 15 Dateien „Amtliche Quelle vorhanden“.
- **Quellen:** eine oder mehrere Web-Adressen, von denen der Text stammt.
- **Entscheidungstext:** meist mit Tenor, Tatbestand und Entscheidungsgründen. Die Randnummern stehen je nach Herkunft als eigene Zeile, als Wort „Randnummer“ oder gar nicht.

## Herkunft

Die URL-Zeilen im Dateikopf zeigen, woher die Texte stammen (alle 274 Dateien haben mindestens eine URL; gezählt nach Spalte `url` im Katalog):

| Website | Nennungen |
|---|---|
| de.openlegaldata.io | 251 |
| recht.nulegal.eu | 11 |
| www.lexika.de | 3 |
| www.gesetze-bayern.de | 2 |
| www.doctrine.de | 2 |
| urteile.ai, www.schleswig-holstein.de, ra.de, voris.wolterskluwer-online.de, nrwe.justiz.nrw.de | je 1 |

Einige Dateien nennen mehr als eine URL. Bei BSG-Entscheidungen verweisen die Einzelseiten zusätzlich auf die PDF-Fassung auf bsg.bund.de (z. B. [[urteil-bsg-2024-12-12-b-3-p-1-24-r]]).

> [!warning] Offen
> Wer die Sammlung zusammengestellt hat und nach welchen Suchbegriffen, steht nicht in den Dateien. Ob die Sammlung alle Entscheidungen eines Zeitraums enthält, ist deshalb nicht bekannt. Sie ist eine Auswahl, keine vollständige Rechtsprechungsübersicht.

## Wie die Sammlung im Wiki erschlossen ist

| Stufe | Was | Wie entstanden |
|---|---|---|
| 1. Katalog | [[urteile-katalog]] und `statistiken/urteile_katalog.csv`: alle 274 Entscheidungen mit Gericht, Datum, Aktenzeichen, Art, Schlagworten, Leitsatz und Tenor | Skript `tools/urteile_katalog.py`, reine Wortsuche, keine KI. Neu bauen mit `python3 tools/urteile_katalog.py` |
| 2. Einzelseiten | 73 Seiten `urteile/urteil-<gericht>-<datum>-<aktenzeichen>.md`: Kurz gesagt, Sachverhalt, Streitfrage, Entscheidung, Kernaussagen mit Randnummern, Bedeutung für die Beratung | von der KI gelesen und zusammengefasst; Kopfdaten mit `gericht`, `datum`, `aktenzeichen`, `instanz`, `ergebnis`, `datei` |
| 3. Übersicht und Themenseiten | [[urteile-uebersicht]] als Einstieg und sieben Themenseiten: [[urteile-pflegegrad-und-module]], [[urteile-kinder]], [[urteile-rueckstufung-und-aufhebung]], [[urteile-gutachten-und-beweis]], [[urteile-fristen-und-verfahren]], [[urteile-besondere-bedarfskonstellation]], [[urteile-leistungsrecht]] | von der KI aus den Einzelseiten verdichtet; Konflikte zwischen Entscheidungen als Warnkasten markiert |
| 4. Test | [[testfragen-urteile]]: sechs geprüfte Testfragen für den Vergleich mit einem normalen KI-Chat | aus den Einzelseiten, gegen die Urteilstexte geprüft |

Ergebnis der 73 gelesenen Entscheidungen aus Sicht der versicherten Person (Kopfdaten `ergebnis`): 9 Erfolg, 6 Teilerfolg, 55 kein Erfolg, 3 sonstiges.

## Grenzen

- **Schlagworte sind nur ein Wegweiser.** Der Katalog vergibt sie per Wortsuche. Ein Schlagwort sagt nur, dass bestimmte Wörter oft genug vorkommen, nicht, dass das Urteil das Thema entscheidet ([[urteile-katalog]]). 28 Einträge haben kein Schlagwort (Spalte `tags` leer).
- **Nicht alles ist gelesen.** 201 der 274 Entscheidungen sind nicht ausgewertet ([[urteile-uebersicht]]). Alle 25 BSG-Entscheidungen haben eine Einzelseite.
- **Fehler in den Urteilstexten.** Mehrere Einzelseiten vermerken Schreib- oder Datumsfehler, z. B. „12.12.2014“ statt 12.12.2024 in BSG, B 3 P 7/23 R, Rn. 14, und ein uneinheitliches Datum bei LSG HH, L 1 P 10/21 ([[urteile-uebersicht]]). Das SG Karlsruhe nennt 70 Euro „für jeden Tag“, Gesetz und BSG sagen „für jede begonnene Woche“ ([[urteile-fristen-und-verfahren]]).
- **Zweitquellen.** Die meisten Texte stammen nicht von der amtlichen Seite des Gerichts. Für Zitate in einem Widerspruch oder einer Klage den amtlichen Text prüfen.
- **Altes und neues Recht.** Ein Teil der Entscheidungen betrifft noch Pflegestufen nach dem Recht bis 31.12.2016 (Schlagwort `altrecht-pflegestufe`: 47 Einträge). Die Urteile zitieren BRi-Fassungen von 2016 bis 2024, nicht die BRi 2026 ([[urteile-pflegegrad-und-module]]).
- **Ausgang nach Zurückverweisung fehlt.** Wie Vorinstanzen nach einer Zurückverweisung entschieden haben, steht oft nicht in der Sammlung (z. B. nach BSG, B 3 P 7/23 R, siehe [[urteile-kinder]]).
- **Rang.** Entscheidungen von SG und LSG binden andere Gerichte nicht. Das BSG ist für die Auslegung maßgeblich; BRi (fachlich) und SGB XI (rechtlich) bleiben die Hauptquellen des Wikis (`CLAUDE.md`, Abschnitt 5).

## Für die Beratung

- **Erst die Themenseite, dann die Einzelseite, dann der Volltext.** Für ein Zitat im Widerspruch immer die Randnummer im Urteilstext nachlesen.
- **Instanz und Datum prüfen.** Ein älteres LSG-Urteil kann durch das BSG überholt sein (Beispiel: Bayerisches LSG, L 4 P 35/20, aufgehoben durch BSG, B 3 P 7/23 R).
- **Ungelesene Urteile mit Vorsicht.** Ein Treffer im Katalog ist noch keine Aussage. Vor der Verwendung das Urteil lesen oder eine Einzelseite anlegen lassen.

## Verwandte Seiten

- [[urteile-katalog]], [[urteile-uebersicht]], [[testfragen-urteile]]
- [[urteile-pflegegrad-und-module]], [[urteile-kinder]], [[urteile-rueckstufung-und-aufhebung]], [[urteile-gutachten-und-beweis]], [[urteile-fristen-und-verfahren]], [[urteile-besondere-bedarfskonstellation]], [[urteile-leistungsrecht]]
- [[so-funktioniert-dieses-wiki]], [[quelle-sgb-xi]], [[quelle-bri-2026]]

## Quellen

- `raw/urteile/*.txt` (274 Dateien), Kopfzeilen und URL-Zeilen; Beispiel: [LSG MV, L 6 P 5/21](../../raw/urteile/255bff7e5250724e.txt)
- `statistiken/urteile_katalog.csv` (Spalten `instanz`, `datum`, `art`, `gericht`, `url`, `tags`, `zeichen`), Stand 2026-12-07
- `tools/urteile_katalog.py` (Verfahren der Schlagwortvergabe)
- Kopfdaten der 73 Einzelseiten in `wiki_pflegebegutachtung/urteile/`
