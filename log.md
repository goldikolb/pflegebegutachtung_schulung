# Log – Wiki Pflegebegutachtung

Chronologisches Tagebuch. Jeder Eintrag beginnt mit `## [Datum] art | Titel` (art = ingest, query, lint, schema).

## [2026-12-07] schema | Regelwerk und Werkzeuge angelegt
- `CLAUDE.md` (Schema, Seitenplan, Vertraulichkeit), `AGENTS.md` (Verweis).
- `tools/urteile_katalog.py`, `tools/wiki_index.py`, `tools/wiki_lint.py`.
- SGB-XI-Paragrafen von gesetze-im-internet.de nach `raw/sgb_xi/` geholt (Abruf 07.12.2026).

## [2026-12-07] ingest | Erstaufbau aus allen Rohquellen
- BRi 2026, SGB XI, PNOG-Referentenentwurf und Einigungspapier 03.12.2026, WIdO, IGES, MD-Reports, KQP, Dienstleistungs-RL, SPRINT, Versichertenbefragung, Überleitungsgutachten, Kursunterlage 2025, Korrelationen, 6 Beispielgutachten + Widerspruch Frau P.
- Urteile: Katalog aller 274; 73 gelesen und als Einzelseite ausgewertet (alle BSG + begutachtungsrelevante LSG/SG).
- Korrektur: PNOG-Rechnung Fall Frau P. um neue Anlage 2 ergänzt (Modul 4: 3 EP → 0) – mit Entwurf nur 2,5 Punkte, kein Pflegegrad.

## [2026-12-07] ingest | Urteils-Themenseiten, Widerspruch, Kursunterlage
- 8 Themenseiten zu den Urteilen; Katalog verlinkt jetzt die 73 ausgewerteten Entscheidungen.
- Widerspruch: Verfahren, Anleitung zum Schreiben, Prüf-Checkliste für Gutachten.
- Kursunterlage: Steckbrief, Leistungen nach Pflegegrad, häufige Bewertungsfehler (rund 100).

## [2026-12-07] ingest | Überleitungsgutachten vertieft
- Ausgefüllter Musterbogen am Seitenbild ausgewertet (Kreuze waren als Text nicht lesbar).
- Neu: Stufen-Erklärung, gutes Beispiel des MD, Fehlerliste des Musterbogens, Überschlagsrechnung (15 Punkte, aber „kein Dauerzustand“).
- Korrigiert: Katze stand im Feld Verhaltensauffälligkeiten (nicht „Sonstiges“); gesetzliche Fristen aus § 18a ergänzt.

## [2026-12-07] ingest | Testfragen und Steckbrief Urteile
- `testfragen-urteile`: 6 geprüfte Fragen für den Test „Wiki gegen normalen Chat“ plus 3 offene Übungsfragen.
- `quelle-urteile`: 274 Entscheidungen (BSG 25, LSG 173, SG 76), 73 ausgewertet.

## [2026-12-07] lint | 0 Befunde
- 182 Seiten, keine toten Links, keine verwaisten Seiten, alle Kopfdaten vollständig.

## [2026-12-07] schema | Überleitungsunterlagen öffentlich
- Ausgefüllter Bogen als synthetisch gekennzeichnet; Vortrag mit © MD Bayern und Original-Link; `raw/ueberleitgutachten/HINWEIS.md` angelegt.

## [2026-12-08] praesentation | Folien fertig, PPTX-Fassung
- Durchlauf über alle 66 HTML-Folien: kein Text läuft über; Ablauf-Folie (Block 4) korrigiert.
- `praesentation/Pflegebegutachtung_Schulung.pptx` aus `index.html` erzeugt (66 Folien, Sprechernotizen, Abschnitte je Block).
- Neu erzeugen nach Änderungen: `tools/pptx_export/pptx_bauen.sh`.

## [2026-12-08] readme | README für Teilnehmende neu geschrieben
- Schnellzugriff mit Badges (shields.io): ZIP, Präsentation, BRi, Wiki, Obsidian, YouTube-Video.
- Schritt-für-Schritt: Herunterladen von GitHub, Präsentation öffnen, Wiki in Obsidian lesen.
- Second Brain nutzen: Chat (Claude, ChatGPT, Gemini), CLI mit VS Code, mit KI lernen; Datenschutz-Hinweis.

## [2026-12-08] veröffentlichung | Lizenz, QR-Code, GitHub Pages vorbereitet
- LICENSE: CC BY 4.0 für eigene Inhalte; fremde Dateien in raw/ ausgenommen (README, Abschnitt Lizenz).
- Folie 65: QR-Code zum Repo (praesentation/assets/img/qr-repo.png) und Hinweis auf die Lizenz; PPTX neu gebaut.
- GitHub Pages vorbereitet: .nojekyll und index.html (leitet zur Präsentation weiter); Badge „online ansehen“.
- GEMINI.md als Verweis auf CLAUDE.md; .gitignore um .DS_Store, ~$*, node_modules, .claude/settings.local.json ergänzt.

## [2026-12-08] readme | Hinweis: nur öffentlich zugängliche Quellen
- README: Kasten oben und Abschnitt „Was im Repo ist – und was nicht“ mit Anleitung zum Ergänzen eigener Dateien; .gitignore um raw/privat ergänzt.

## [2026-12-08] praesentation | Neue PNOG-Folie zu § 14, Quelle umbenannt
- Neue Folie 51 „Sechs Monate mit hoher Wahrscheinlichkeit“ (PNOG-RefE, Art. 1 Nr. 15, S. 31; Begründung S. 190); sgb-xi-14 um fremdanamnestische Angaben ergänzt.
- Nicht öffentliche Lehrquelle heißt jetzt überall „Kursunterlage“ (Seite quelle-kursunterlage), identifizierende Angaben entfernt. PPTX neu gebaut (67 Folien).

## [2026-12-08] praesentation | WIdO-Diagramme zu den Schwellenwerten
- Drei neue PNOG-Folien nach „Höhere Schwellenwerte“: Abb. 2 (echte Punkteverteilung 2024, WIdO 2026, S. 9) mit 20,5 % aus Tab. 3, Abb. 3 (Zunahme 2017–2024, S. 10) und Abb. 4 (Simulation, S. 15) mit „bis zu doppelt so viele“ (S. 19).
- Diagramme als Bildzitat aus dem PDF ausgeschnitten; README-Lizenzabschnitt ergänzt; Agenda PNOG jetzt 9 Folien. PPTX neu gebaut (70 Folien).

## [2026-12-08] ingest | WIdO-Simulation im Wiki erklärt
- schwellenwert-effekt, Befund 4: Frage hinter der Simulation, Ablauf in fünf Schritten, Einwand „echte Daten sind schon verschoben“, Qualitätsprüfung (Anhang S. 23) und Grenzen ergänzt (WIdO 2026, S. 12–15, 19, 23).
