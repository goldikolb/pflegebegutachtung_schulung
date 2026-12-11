# Regelwerk für dieses Second Brain (Pflegebegutachtung)

Diese Datei ist das **Schema**. Sie sagt der KI, wie das Wiki aufgebaut ist und wie sie es pflegt.
Die KI liest diese Datei zu Beginn jeder Sitzung. Mensch und KI entwickeln sie gemeinsam weiter.

## 1. Zweck

- Das Repo ist Schulungsmaterial für angehende Pflegeberaterinnen und Pflegeberater.
- Es zeigt zugleich, wie man ein eigenes Second Brain baut (Muster: `llm_wiki_prompt.md`).
- Leser kennen das Prinzip der Pflegebegutachtung, aber keine Details. Sie sind keine KI-Fachleute.

## 2. Die drei Schichten

| Schicht | Ort | Wer schreibt | Regel |
|---|---|---|---|
| Rohquellen | `raw/` | der Mensch | Die KI liest nur. Sie ändert dort nichts. |
| Wiki | `wiki_pflegebegutachtung/` | die KI | Die KI legt Seiten an, ergänzt sie und hält die Links aktuell. |
| Schema | `CLAUDE.md` | beide | Änderungen nur nach Absprache. |

Weitere Ordner: `index.md` (Katalog aller Seiten, wird per Skript erzeugt), `log.md` (Tagebuch),
`tools/` (kleine Skripte), `statistiken/` (Zahlen als CSV), `praesentation/` (Folien),
`reports/` (Antworten und Auswertungen, die aufbewahrt werden), `design/` (Gestaltungsvorlage).

## 3. Vertraulichkeit

- `raw/secret/` und `raw/dummy_gutachten/` stehen in `.gitignore`. Die **Originaldateien** werden nie veröffentlicht.
- Die **Inhalte** daraus dürfen ins Wiki und auf Folien. Erlaubt sind eigene Zusammenfassungen und kurze Zitate.
  Nicht erlaubt ist das seitenweise Abschreiben dieser Dokumente.
- Fälle heißen immer neutral: „Frau P.“, „Herr P.“, „Fall 01“ bis „Fall 04“. Keine Namen, Adressen,
  Geburtsdaten, Versichertennummern, Namen von Gutachtern oder Ärzten.

## 4. Aufbau des Wikis

```
wiki_pflegebegutachtung/
  grundlagen/    Begriffe, Instrument, Pflegegrade, Ablauf, Fristen, Antragsarten
  gutachten/     Aufbau des Formulargutachtens (F 1 bis F 9)
  module/        Die sechs Module mit allen Kriterien
  kinder/        Begutachtung von Kindern und Jugendlichen
  widerspruch/   Verfahren, Anleitung, Checkliste, Schwellenwert-Effekt
  recht/         SGB XI (nur begutachtungsrelevante Paragrafen) und PNOG
  faelle/        Die Beispiel-Gutachten als Fallseiten
  statistik/     Zahlen aus Berichten und Studien
  qualitaet/     Qualitätssicherung, Dienstleistung, Videobegutachtung
  urteile/       Katalog, Themenseiten, einzelne Urteile
  quellen/       Je Rohquelle eine Steckbrief-Seite
  second-brain/  Wie dieses Wiki funktioniert, Testfragen, Glossar
```

Dateinamen: klein, ohne Umlaute, mit Bindestrich (`modul-1-mobilitaet.md`). Jeder Dateiname ist im ganzen Wiki einmalig.

## 5. Seitenformat

Jede Seite beginnt mit diesem Kopf:

```yaml
---
typ: konzept            # konzept | modul | gutachtenteil | recht | fall | statistik | urteil | urteilsthema | quelle | meta | katalog
titel: Modul 1 – Mobilität
kurz: Ein Satz, der sagt, was auf der Seite steht (max. 160 Zeichen).
stand: 2026-12-07
quellen: [raw/bri/BRi_pflegebegutachtung_1026.pdf]
tags: [modul, mobilitaet]
pnog: nein              # ja = das PNOG ändert etwas an diesem Thema
---
```

Danach folgt dieser Aufbau (Abschnitte ohne Inhalt weglassen):

1. `# Titel`
2. `## Kurz gesagt` – 2 bis 4 Sätze für Einsteiger.
3. Der Hauptteil mit sprechenden Überschriften, Tabellen und Listen.
4. `## Für die Beratung` – was Pflegeberater daraus praktisch machen.
5. `## Änderung durch das PNOG` – nur wenn `pnog: ja`. Immer mit dem Hinweis „PNOG: noch nicht in Kraft“ und dem Stand (Datum). Gilt bis zur Verkündung im Bundesgesetzblatt.
6. `## Verwandte Seiten` – Links.
7. `## Quellen` – Quelle mit Seitenzahl oder Paragraf.

### Schreibregeln

- Sprache: Deutsch, klar und kurz. Fachwort beim ersten Auftreten erklären.
- **Keine Aussage ohne Quelle.** Im Text steht der Beleg in Klammern: `(BRi 2026, S. 55)`, `(§ 15 Abs. 3 SGB XI)`,
  `(WIdO 2026, S. 12)`, `(Fall Frau P., F 4.3)`.
- Nichts erfinden. Zahlen, Punktwerte, Fristen und Paragrafen exakt aus der Quelle übernehmen.
  Wenn etwas unklar ist: `> [!warning] Offen` und die Frage hinschreiben.
- Widersprechen sich zwei Quellen, beide nennen: `> [!warning] Widerspruch zwischen Quellen`.
- Die BRi ist für fachliche Fragen maßgeblich, das SGB XI für rechtliche. Die Kursunterlage ergänzt und erklärt.
- Geltendes Recht und PNOG-Entwurf nie vermischen. Der Entwurf steht immer im eigenen Abschnitt.
- Links im Obsidian-Format: `[[modul-1-mobilitaet]]` oder `[[modul-1-mobilitaet|Modul 1]]`.
  Nur auf Seiten verlinken, die im Seitenplan (Abschnitt 8) stehen oder schon existieren.
- Rohquellen so verlinken: `[BRi 2026](../../raw/bri/BRi_pflegebegutachtung_1026.pdf)`.
  Dateien aus `raw/secret` und `raw/dummy_gutachten` nur nennen, nicht verlinken.
- Merkhilfen und Beispiele sind erwünscht. Hinweise in Obsidian-Kästen: `> [!tip]`, `> [!example]`, `> [!warning]`.

### Kurzbezeichnungen der Quellen

| Kürzel | Datei |
|---|---|
| BRi 2026 | `raw/bri/BRi_pflegebegutachtung_1026.pdf` (in Kraft seit 01.10.2026) |
| SGB XI | `raw/sgb_xi/*.md` (Abruf 07.12.2026) |
| PNOG-RefE | `raw/pnog/referententwurf_alt.pdf` |
| PNOG-Einigung | `raw/pnog/aenderungen_referentenentwurf_vorl.pdf` (Papier vom 03.12.2026, nicht amtlich) |
| PNOG-BE | `raw/pnog/beschlussfassung_pnog_111226.pdf` (Beschlussempfehlung Gesundheitsausschuss, Drucksache 21/9687 vom 09.12.2026; jüngste PNOG-Quelle) |
| WIdO | `raw/studien/wido_pflegebegutachtung.pdf` |
| IGES | `raw/studien/IGES_Entwicklung_Pflegepraevalenz_Abschlussbericht.pdf` |
| MD-Report | `raw/md_bund/reports/*.pdf` |
| Kursunterlage | `raw/secret/` (nicht öffentlich) |
| Korrelationen | `raw/secret/Korrelationen.pdf` (nicht öffentlich) |
| Fall 01–04, Frau P., Herr P. | `raw/dummy_gutachten/*.pdf` (nicht öffentlich) |

## 6. Arbeitsabläufe

### Neue Quelle einpflegen („ingest“)
1. Quelle lesen. Die wichtigsten Punkte kurz mit dem Menschen besprechen.
2. Steckbrief in `quellen/` anlegen.
3. Betroffene Themenseiten ergänzen oder neu anlegen. Widersprüche zu bestehenden Aussagen markieren.
4. `python3 tools/wiki_index.py` und `python3 tools/wiki_lint.py` ausführen.
5. Eintrag in `log.md`: `## [JJJJ-MM-TT] ingest | Titel` plus 2 bis 5 Zeilen, was sich geändert hat.

### Frage beantworten („query“)
1. Zuerst `index.md` lesen, dann die passenden Wiki-Seiten. Rohquellen nur zum Nachprüfen öffnen.
2. Antwort mit Belegen geben. Fehlt etwas im Wiki, das offen sagen.
3. Gute Antworten als neue Seite ablegen (Wiki oder `reports/`). Eintrag in `log.md`: `## [Datum] query | Frage`.

### Wiki prüfen („lint“)
1. `python3 tools/wiki_lint.py` zeigt tote Links, verwaiste Seiten und fehlende Kopfdaten.
2. Zusätzlich inhaltlich prüfen: Widersprüche, veraltete Aussagen, fehlende Seiten.
3. Eintrag in `log.md`: `## [Datum] lint | Ergebnis`.

### Urteile
- `python3 tools/urteile_katalog.py` baut den Katalog aller Urteile neu (Wortsuche, keine KI).
- Ein gelesenes Urteil bekommt eine eigene Seite `urteile/urteil-<gericht>-<jjjj-mm-tt>-<aktenzeichen>.md`
  (Beispiel: `urteil-bsg-2021-02-11-b-3-p-3-20-r.md`) mit den Abschnitten:
  Kurz gesagt, Sachverhalt, Streitfrage, Entscheidung, Kernaussagen, Bedeutung für die Beratung, Quelle.
  Kopfdaten zusätzlich: `gericht`, `datum`, `aktenzeichen`, `instanz` (BSG/LSG/SG), `ergebnis`
  (`erfolg` | `teilerfolg` | `kein-erfolg` | `sonstiges` aus Sicht der versicherten Person), `datei`.
- Aktenzeichen und Datum immer aus der ersten Zeile der Urteilsdatei übernehmen. Nie aus dem Gedächtnis zitieren.

## 7. Präsentation

- Folien liegen in `praesentation/`. Sie entstehen aus dem Wiki, nicht direkt aus den Rohquellen.
- Gestaltung nach `design/DESIGN-minimax.md` (schlicht, neutral, kein Nui-Care-Design).
- Jede Folie mit Zahlen nennt die Quelle.

## 8. Seitenplan

Auf diese Dateinamen darf verlinkt werden. Neue Seiten hier nachtragen.

**grundlagen/** `pflegebeduerftigkeitsbegriff`, `begutachtungsinstrument`, `selbstaendigkeit-bewerten`,
`pflegegrade-und-schwellenwerte`, `berechnung-des-pflegegrads`, `besondere-bedarfskonstellation`,
`ablauf-der-begutachtung`, `fristen`, `antragsarten`, `erstantrag`, `hoeherstufungsantrag`,
`wiederholungsbegutachtung`, `rueckstufung`, `begutachtungsarten`, `akteure`, `digitale-prozesse`,
`leistungen-nach-pflegegrad`

**gutachten/** `formulargutachten-aufbau`, `f1-vorgeschichte-und-versorgungssituation`, `f2-gutachterlicher-befund`,
`f3-pflegebegruendende-diagnosen`, `f4-module-im-gutachten`, `f5-ergebnis-der-begutachtung`,
`f6-ausserhaeusliche-aktivitaeten-und-haushalt`, `f7-empfehlungen-praevention-reha`,
`f8-hinweise-fuer-die-pflegekasse`, `f9-prognose`, `rehabilitationsempfehlung`, `hilfsmittel-und-pflegehilfsmittel`

**module/** `modul-1-mobilitaet`, `modul-2-kognition-kommunikation`, `modul-3-verhalten-psyche`,
`modul-4-selbstversorgung`, `modul-5-krankheit-therapie`, `modul-6-alltagsleben`, `haeufige-bewertungsfehler`

**kinder/** `kinderbegutachtung`, `kinder-altersentsprechende-selbstaendigkeit`, `kinder-module-besonderheiten`

**widerspruch/** `widerspruchsverfahren`, `widerspruch-schreiben`, `gutachten-pruefen-checkliste`,
`schwellenwert-effekt`, `fall-frau-p-widerspruch`

**recht/** `sgb-xi-uebersicht`, `sgb-xi-14`, `sgb-xi-15`, `sgb-xi-17`, `sgb-xi-18`, `sgb-xi-18a`, `sgb-xi-18b`,
`sgb-xi-18c`, `sgb-xi-18d`, `sgb-xi-18e`, `sgb-xi-33`, `sgb-xi-53d`, `sgb-xi-140`, `sgb-xi-142a`,
`sgb-xi-anlagen-1-und-2`, `pnog-uebersicht`, `pnog-schwellenwerte`, `pnog-paragrafen-synopse`,
`pnog-einigung-2026-12-03`, `pnog-uebergang-und-bestandsschutz`, `pnog-beschlussempfehlung-2026-12-09`

**faelle/** `faelle-uebersicht`, `fall-01`, `fall-02`, `fall-03`, `fall-04`, `fall-frau-p`, `fall-herr-p`

**statistik/** `begutachtungsstatistik`, `widerspruchsstatistik`, `pflegepraevalenz`, `versichertenbefragung`,
`korrelationen-der-module`

**qualitaet/** `qualitaetssicherung-kqp`, `dienstleistungsorientierung`, `videobegutachtung-sprint`,
`ueberleitungsgutachten`

**urteile/** `urteile-katalog`, `urteile-uebersicht`, `urteile-pflegegrad-und-module`, `urteile-rueckstufung-und-aufhebung`,
`urteile-kinder`, `urteile-gutachten-und-beweis`, `urteile-fristen-und-verfahren`,
`urteile-besondere-bedarfskonstellation`, `urteile-leistungsrecht`, plus Einzelseiten `urteil-…`

**quellen/** `quelle-bri-2026`, `quelle-sgb-xi`, `quelle-pnog-referentenentwurf`, `quelle-pnog-einigungspapier`, `quelle-pnog-beschlussempfehlung`,
`quelle-wido-studie`, `quelle-iges-pflegepraevalenz`, `quelle-md-report-pflegegutachten`,
`quelle-versichertenbefragung`, `quelle-kqp-verfahrenshandbuch`, `quelle-rl-qualitaetssicherung`,
`quelle-dienstleistungs-richtlinien`, `quelle-sprint-studie`, `quelle-ueberleitungsgutachten`,
`quelle-kursunterlage`, `quelle-korrelationen`, `quelle-beispielgutachten`, `quelle-urteile`

**second-brain/** `so-funktioniert-dieses-wiki`, `testfragen-urteile`, `glossar`
