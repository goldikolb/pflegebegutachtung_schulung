---
typ: meta
titel: So funktioniert dieses Second Brain
kurz: Wie dieses Wiki aufgebaut ist, wie die KI es pflegt und wie man sich selbst ein Second Brain für die Pflegeberatung baut.
stand: 2026-12-07
quellen: [llm_wiki_prompt.md, video_anleitung/youtube_quelle.md, CLAUDE.md]
tags: [second-brain, meta, ki]
pnog: nein
---

# So funktioniert dieses Second Brain

## Kurz gesagt

Ein Second Brain ist ein **zweites Gedächtnis aus Textdateien**. Sie sammeln Ihre Quellen (Richtlinien, Gesetze, Studien, Urteile). Eine KI liest diese Quellen und schreibt daraus ein Wiki: kurze, verlinkte Seiten zu jedem Thema. Wenn Sie später eine Frage haben, liest die KI zuerst das Wiki und antwortet mit Belegen. Das Wiki wird mit jeder Quelle und jeder Frage besser.

> [!tip] Das Bild für die Schulung
> Die Rohquellen sind der **Aktenschrank**. Das Wiki ist der **gut sortierte Ordner mit Registerblättern**, den eine fleißige Kollegin für Sie anlegt. Die Datei `CLAUDE.md` ist die **Arbeitsanweisung** für diese Kollegin.

## Warum nicht einfach ChatGPT fragen?

| Normaler KI-Chat | Second Brain |
|---|---|
| Die KI antwortet aus ihrem allgemeinen Trainingswissen. Das kann veraltet sein (z. B. Begutachtungs-Richtlinien vor 2026). | Die KI antwortet aus **Ihren** Quellen, z. B. der BRi in der Fassung vom 01.10.2026. |
| Quellen und Aktenzeichen werden manchmal erfunden. | Jede Aussage im Wiki hat einen Beleg (Seite, Paragraf, Aktenzeichen). Man kann nachprüfen. |
| Jede Frage beginnt bei null. Nichts wird gesammelt. | Gute Antworten werden als neue Seite abgelegt. Das Wissen wächst. |
| Hochgeladene Dateien werden bei jeder Frage neu durchsucht. | Das Wissen ist **einmal** gelesen, sortiert und verlinkt. |

Den Unterschied zeigen die [[testfragen-urteile]]: Fragen zu 73 ausgewerteten Gerichtsentscheidungen, die ein normaler Chat kaum belegt beantworten kann.

## Die drei Schichten

| Schicht | In diesem Repo | Wer schreibt | Regel |
|---|---|---|---|
| 1. Rohquellen | `raw/` | Sie | Bleiben unverändert. Die KI liest nur. |
| 2. Wiki | `wiki_pflegebegutachtung/` | die KI | Die KI legt Seiten an, verlinkt sie und hält sie aktuell. |
| 3. Regelwerk („Schema“) | `CLAUDE.md` | Sie und die KI gemeinsam | Sagt der KI, wie Seiten aussehen und wie sie arbeitet. |

Dazu kommen zwei Hilfsdateien:

- `index.md` – das **Inhaltsverzeichnis** aller Seiten mit je einem Satz. Die KI liest es zuerst.
- `log.md` – das **Tagebuch**: Was wurde wann eingepflegt, gefragt, geprüft?

## Was in diesem Wiki steckt

| Bereich | Inhalt | Einstieg |
|---|---|---|
| Grundlagen | Pflegebedürftigkeit, Instrument, Pflegegrade, Ablauf, Fristen, Antragsarten | [[pflegebeduerftigkeitsbegriff]], [[antragsarten]] |
| Gutachten | Aufbau des Formulargutachtens von F 1 bis F 9 | [[formulargutachten-aufbau]] |
| Module | Alle Kriterien der Module 1 bis 6 mit Punkten | [[modul-1-mobilitaet]] … [[modul-6-alltagsleben]] |
| Kinder | Was bei Kindern anders ist | [[kinderbegutachtung]] |
| Widerspruch | Verfahren, Anleitung, Schwellenwert-Effekt, Fall Frau P. | [[widerspruch-schreiben]], [[schwellenwert-effekt]] |
| Recht | Begutachtungsrelevante Paragrafen des SGB XI und das geplante PNOG | [[sgb-xi-uebersicht]], [[pnog-paragrafen-synopse]] |
| Fälle | Sechs Beispiel-Gutachten | [[faelle-uebersicht]] |
| Statistik | Zahlen aus WIdO-Studie, MD-Berichten, IGES-Studie | [[widerspruchsstatistik]] |
| Urteile | Katalog aller 274 Entscheidungen, 73 davon ausgewertet | [[urteile-uebersicht]] |
| Quellen | Steckbrief jeder Rohquelle | [[quelle-bri-2026]] |

## Die drei Arbeitsschritte

### 1. Einpflegen („Ingest“)

Sie legen eine neue Datei in `raw/` und sagen der KI: *„Pflege die neue Quelle ein.“*

Die KI liest die Quelle, legt einen Steckbrief an, ergänzt die passenden Themenseiten, markiert Widersprüche zu älteren Aussagen und schreibt einen Eintrag ins Tagebuch.

> [!example] Beispiel aus diesem Repo
> Das PNOG-Einigungspapier vom 03.12.2026 kam als letzte Quelle dazu. Die KI hat daraus die Seite [[pnog-einigung-2026-12-03]] geschrieben und sie mit dem Abschnitt „Änderung durch das PNOG“ auf [[leistungen-nach-pflegegrad]] verknüpft. Sie hat auch festgehalten, was das Papier **nicht** ändert: Zu Schwellenwerten und Punktbereichen sagt es nichts.

### 2. Fragen („Query“)

Sie fragen zum Beispiel: *„Zählt es bei Ängsten, wenn der Sohn nachts nur dabei ist?“*

Die KI liest `index.md`, öffnet die passenden Seiten ([[modul-3-verhalten-psyche]], [[urteile-pflegegrad-und-module]]) und antwortet mit Belegen. Eine gute Antwort kann als neue Seite gespeichert werden.

### 3. Prüfen („Lint“)

Ab und zu sagen Sie: *„Prüfe das Wiki.“*

Ein kleines Programm findet tote Links und Seiten ohne Quellenangabe (`python3 tools/wiki_lint.py`). Die KI sucht zusätzlich nach Widersprüchen und veralteten Aussagen.

## Die Werkzeuge

| Werkzeug | Wofür | Muss man es haben? |
|---|---|---|
| **Obsidian** | Programm zum Lesen und Durchklicken der Seiten; die Graph-Ansicht zeigt das Wissensnetz | Empfohlen, kostenlos für private Nutzung |
| **KI-Agent mit Zugriff auf einen Ordner** | Liest Quellen und schreibt Wiki-Seiten. Hier: Claude Code. Andere sind möglich. | Ja |
| **Kleine Skripte** in `tools/` | Index bauen, Wiki prüfen, Urteile-Katalog erstellen | Nein, aber hilfreich |
| **Design-Vorlage** in `design/` | Eine frei verfügbare Gestaltungsvorlage aus dem Internet für die Folien | Nein |

## Selbst anfangen: in fünf Schritten

Die Anleitung im Video (siehe `video_anleitung/youtube_quelle.md`) und die Begleitseite mit dem Startprompt folgen demselben Muster wie dieses Repo.

1. **Ordner anlegen** – zum Beispiel `mein-second-brain/` mit einem Unterordner `raw/`.
2. **Startprompt einfügen** – den Prompt von der Begleitseite oder die Datei `llm_wiki_prompt.md` aus diesem Repo in den KI-Agenten kopieren. Die KI stellt ein paar Rückfragen (Wofür? Welche erste Quelle?) und legt die Struktur an.
3. **Erste Quelle einpflegen** – mit einer einzigen, überschaubaren Quelle beginnen, z. B. dem Kapitel zu einem Modul.
4. **Fragen stellen und Antworten prüfen** – Stimmen die Seitenangaben? Fehlt etwas? Regeln, die Ihnen wichtig sind, in `CLAUDE.md` ergänzen lassen.
5. **Wachsen lassen** – Quelle für Quelle. Nach ein paar Wochen ist das Wiki ein Nachschlagewerk, das genau zu Ihrer Arbeit passt.

> [!warning] Datenschutz in der Pflegeberatung
> Gesundheitsdaten von Klientinnen und Klienten gehören **nicht** ungeprüft in einen KI-Dienst. In ein Second Brain gehören allgemeine Quellen (Richtlinien, Gesetze, Studien, Urteile) und anonymisierte oder erfundene Fälle. Bei echten Fällen gelten die Regeln Ihres Arbeitgebers und der DSGVO.

> [!warning] Die KI ist eine Kollegin, keine Instanz
> Auch ein gutes Wiki kann Fehler enthalten. Die Belege sind dazu da, dass Sie nachprüfen. Für die Begutachtung gilt immer der Originaltext der BRi und des SGB XI.

## Verwandte Seiten

- [[testfragen-urteile]] – der Praxistest: Wiki gegen normalen Chat
- [[glossar]] – Fachbegriffe
- [[urteile-uebersicht]] – wie die Urteile erschlossen sind
- [[quelle-bri-2026]] – die wichtigste Quelle

## Quellen

- Idee und Begriffe (Ingest, Query, Lint, index.md, log.md): `llm_wiki_prompt.md` im Projektordner (LLM-Wiki-Muster nach Andrej Karpathy).
- Video „Second Brain mit KI bauen: Der komplette Workshop (vom Anfänger zum Profi)“ und Begleitseite mit Startprompt: siehe `video_anleitung/youtube_quelle.md`.
- Regelwerk dieses Wikis: `CLAUDE.md`.
