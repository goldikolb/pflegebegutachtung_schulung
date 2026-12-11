# Pflegebegutachtung – und wie baue ich mir ein Second Brain?

Schulungsmaterial für angehende Pflegeberaterinnen und Pflegeberater.
Von **Christian Kolb**, Stand Dezember 2026.

[![Alles herunterladen](https://img.shields.io/badge/Alles%20herunterladen-ZIP-2ea44f?style=for-the-badge&logo=github)](https://github.com/goldikolb/pflegebegutachtung_schulung/archive/refs/heads/main.zip)
[![Präsentation PowerPoint](https://img.shields.io/badge/Pr%C3%A4sentation-PowerPoint-c43e1c?style=for-the-badge)](https://github.com/goldikolb/pflegebegutachtung_schulung/raw/main/praesentation/Pflegebegutachtung_Schulung.pptx)
[![Präsentation online](https://img.shields.io/badge/Pr%C3%A4sentation-online%20ansehen-1f6feb?style=for-the-badge)](https://goldikolb.github.io/pflegebegutachtung_schulung/praesentation/)
[![Begutachtungs-Richtlinien 2026](https://img.shields.io/badge/Begutachtungs--Richtlinien-PDF-6e40c9?style=for-the-badge)](raw/bri/BRi_pflegebegutachtung_1026.pdf)

[![Wiki Inhaltsverzeichnis](https://img.shields.io/badge/Wiki-Inhaltsverzeichnis-555555?style=for-the-badge)](index.md)
[![Obsidian](https://img.shields.io/badge/Lesen%20mit-Obsidian-7c3aed?style=for-the-badge&logo=obsidian&logoColor=white)](https://obsidian.md)
[![YouTube Video](https://img.shields.io/badge/Video-Second%20Brain%20bauen-ff0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtu.be/jkEIP4drcvs)
[![Lizenz CC BY 4.0](https://img.shields.io/badge/Lizenz-CC%20BY%204.0-ef9421?style=for-the-badge&logo=creativecommons&logoColor=white)](LICENSE)

Das Repo hat zwei Aufgaben:

1. **Fachwissen zur Pflegebegutachtung.** Begutachtungs-Richtlinien 2026, SGB XI, das geplante PNOG, Statistiken, Urteile, Beispielgutachten, Widerspruch.
2. **Ein Beispiel für ein „Second Brain“.** Eine KI liest Rohquellen und schreibt daraus ein verlinktes Wiki. Sie hält es aktuell, wenn neue Quellen dazukommen.

![Das Wiki als Netz: jeder Punkt ist eine Seite, jede Linie ein Link](praesentation/assets/img/wiki-graph.png)

---

## Das Wichtigste auf einen Blick

| Was | Wo |
|---|---|
| Die Präsentation der Schulung | [online im Browser](https://goldikolb.github.io/pflegebegutachtung_schulung/praesentation/) oder im Ordner [`praesentation/`](praesentation/): `Pflegebegutachtung_Schulung.pptx` (PowerPoint) und `index.html` (Browser) |
| Die Begutachtungs-Richtlinien 2026 (BRi) | [`raw/bri/BRi_pflegebegutachtung_1026.pdf`](raw/bri/BRi_pflegebegutachtung_1026.pdf) |
| Das Wiki (das „Second Brain“) | Ordner [`wiki_pflegebegutachtung/`](wiki_pflegebegutachtung/), Inhaltsverzeichnis in [`index.md`](index.md) |
| Die Regeln für die KI | [`CLAUDE.md`](CLAUDE.md) |
| Alle anderen Quellen (SGB XI, PNOG, Studien, Urteile …) | Ordner [`raw/`](raw/) |

> [!IMPORTANT]
> In diesem Repo liegen **ausschließlich öffentlich zugängliche Quellen**: Gesetze, Richtlinien, Berichte, Studien, Urteile und Formulare, die jeder im Internet abrufen kann.
> Wenn Sie das Repo für sich auf dem eigenen Rechner nutzen, können Sie **eigene Dateien ergänzen**. Mehr dazu unter [Was im Repo ist – und was nicht](#was-im-repo-ist--und-was-nicht).

---

## 1. Dateien von GitHub herunterladen

GitHub ist eine Internetseite, auf der man Dateien und Ordner ablegt und teilt.
Sie sehen gerade so einen Ordner. Sie brauchen **kein Konto**, um etwas herunterzuladen.

### Alles auf einmal (empfohlen)

1. Klicken Sie oben auf den grünen Knopf **„Alles herunterladen“**.
   Oder: Klicken Sie oben rechts auf der Seite auf den grünen Knopf **„<> Code“** und dann auf **„Download ZIP“**.
2. Ihr Browser speichert eine Datei `pflegebegutachtung_schulung-main.zip` im Ordner „Downloads“.
3. Entpacken Sie die ZIP-Datei:
   - **Windows:** Rechtsklick auf die Datei → „Alle extrahieren …“ → „Extrahieren“.
   - **Mac:** Doppelklick auf die Datei.
4. Sie haben jetzt einen normalen Ordner mit allen Dateien. Legen Sie ihn ab, wo Sie ihn wiederfinden, zum Beispiel unter „Dokumente“.

### Nur eine einzelne Datei

1. Klicken Sie sich durch die Ordner bis zur Datei, zum Beispiel `praesentation` → `Pflegebegutachtung_Schulung.pptx`.
2. Klicken Sie auf den Dateinamen.
3. Klicken Sie oben rechts auf das Symbol mit dem Pfeil nach unten (**„Download raw file“**).

> [!TIP]
> PDF-Dateien zeigt GitHub direkt im Browser an. Zum Speichern nehmen Sie auch hier den Pfeil nach unten.

---

## 2. Die Präsentation ansehen

Am schnellsten: **[Präsentation online ansehen](https://goldikolb.github.io/pflegebegutachtung_schulung/praesentation/)**. Das geht ohne Download, auch auf dem Handy.

Nach dem Herunterladen gibt es die Präsentation in zwei Fassungen. Der Inhalt ist gleich.

| Fassung | So öffnen | Gut für |
|---|---|---|
| `Pflegebegutachtung_Schulung.pptx` | Doppelklick, öffnet PowerPoint (oder Keynote, LibreOffice) | Ansehen, eigene Notizen, Folien ändern |
| `index.html` | Doppelklick, öffnet den Browser. Der Ordner `assets` muss daneben liegen. | Vortrag mit Sprechernotizen, ohne PowerPoint |

Tasten in der Browser-Fassung:

| Taste | Wirkung |
|---|---|
| Pfeil rechts / links | nächste / vorige Folie |
| `O` | Übersicht aller Folien |
| `N` | Sprechernotizen ein und aus |
| `F` | Vollbild |

> [!NOTE]
> Einige Folien verlinken auf die Beispielgutachten. Diese Dateien sind nicht öffentlich (siehe unten). Die Links führen deshalb ins Leere.

---

## 3. Das Wiki lesen

Das Wiki besteht aus einfachen Textdateien (Markdown, Endung `.md`).
Sie können die Seiten direkt hier auf GitHub lesen. Die Links zwischen den Seiten (`[[…]]`) funktionieren auf GitHub aber nicht.

Besser geht es mit **Obsidian** (kostenlos):

1. Obsidian herunterladen und installieren: <https://obsidian.md>
2. Obsidian starten → **„Ordner als Vault öffnen“** → den entpackten Ordner auswählen.
3. Links anklicken, um von Seite zu Seite zu springen. Die **Graph-Ansicht** (Symbol links in der Leiste) zeigt das ganze Netz.

Ein guter Einstieg ist die Seite `wiki_pflegebegutachtung/second-brain/so-funktioniert-dieses-wiki.md`.

---

## 4. Das Second Brain mit KI nutzen

Das Wiki ist so gebaut, dass eine KI damit arbeiten kann. Sie können ihm Fragen stellen.
Sie können auch neue Quellen einpflegen lassen. Das heißt **Ingest**: Die KI liest eine neue Quelle und ergänzt das Wiki.

Es gibt drei Wege. Fangen Sie mit Weg A an.

> [!WARNING]
> **Keine echten Personendaten in KI-Chats hochladen.** Gutachten, Arztbriefe und Pflegedokumentation von echten Menschen gehören nicht in ChatGPT, Claude oder Gemini. Erst alle Namen, Geburtsdaten, Adressen und Versichertennummern entfernen.

### Weg A: Im Chat (Claude, ChatGPT oder Gemini)

Das geht ohne Installation, direkt im Browser.

**Fragen stellen**

1. Öffnen Sie [Claude](https://claude.ai), [ChatGPT](https://chatgpt.com) oder [Gemini](https://gemini.google.com).
2. Fügen Sie Dateien zum Chat hinzu (Büroklammer oder „+“):
   - `CLAUDE.md` (die Regeln),
   - `index.md` (das Inhaltsverzeichnis),
   - die Wiki-Seiten zu Ihrem Thema, zum Beispiel `wiki_pflegebegutachtung/module/modul-4-selbstversorgung.md`.
3. Stellen Sie Ihre Frage, zum Beispiel:

   ```text
   Lies zuerst CLAUDE.md und index.md. Beantworte dann meine Frage nur mit
   den hochgeladenen Wiki-Seiten und nenne zu jeder Aussage die Quelle.
   Frage: Wie wird „Essen“ in Modul 4 bewertet?
   ```

> [!TIP]
> Wenn Sie oft mit dem Wiki arbeiten: Legen Sie ein **Projekt** an (bei Claude und ChatGPT „Projekte“, bei Gemini „Gems“) und laden Sie die Dateien dort einmal hoch. Dann sind sie in jedem neuen Chat dabei.

**Ingest: eine neue Quelle einpflegen**

1. Laden Sie `CLAUDE.md`, `index.md` und die neue Quelle hoch (zum Beispiel ein neues Urteil als PDF).
2. Schreiben Sie:

   ```text
   Mach einen Ingest nach den Regeln in CLAUDE.md (Abschnitt 6).
   Neue Quelle: die hochgeladene Datei.
   Gib mir jede neue oder geänderte Wiki-Seite vollständig als Markdown aus,
   jeweils mit Dateiname und Ordner.
   ```

3. Die KI im Chat kann keine Dateien in Ihren Ordner schreiben. Kopieren Sie deshalb jede Seite aus der Antwort.
   Legen Sie sie in Obsidian als neue Notiz im genannten Ordner an, oder ersetzen Sie den Text der bestehenden Seite.

### Weg B: Mit einem KI-Programm auf dem eigenen Rechner (CLI)

Eine **CLI** ist ein Programm, das man über Texteingabe steuert, ohne Knöpfe. Der Vorteil: Die KI liest und schreibt die Dateien im Ordner selbst. Sie sieht das ganze Wiki auf einmal, und Sie müssen nichts kopieren.

Am einfachsten geht das mit dem kostenlosen Editor **Visual Studio Code** (kurz VS Code).

1. VS Code installieren: <https://code.visualstudio.com>
2. In VS Code: **Datei → Ordner öffnen …** → den entpackten Ordner auswählen.
3. **Terminal → Neues Terminal.** Unten öffnet sich ein Fenster für Texteingaben.
4. Ein KI-Programm einmalig installieren. Wählen Sie eines und tippen Sie die Zeile ins Terminal:

   | Programm | Installation | Was Sie brauchen |
   |---|---|---|
   | Claude Code | Mac: `curl -fsSL https://claude.ai/install.sh \| bash`<br>Windows: `irm https://claude.ai/install.ps1 \| iex` | ein bezahltes Claude-Abo |
   | Codex (OpenAI) | `npm install -g @openai/codex` | ein ChatGPT-Abo und [Node.js](https://nodejs.org) |
   | Gemini CLI (Google) | `npm install -g @google/gemini-cli` | ein Google-Konto und [Node.js](https://nodejs.org) |

5. Programm starten: `claude`, `codex` oder `gemini` eintippen und Enter drücken. Beim ersten Start melden Sie sich an.
6. Jetzt schreiben Sie wie im Chat, zum Beispiel:

   ```text
   Lies CLAUDE.md. Was muss ich bei einer Höherstufung beachten?
   ```

   ```text
   Ich habe eine neue Datei in raw/urteile/ abgelegt. Mach einen Ingest nach CLAUDE.md.
   ```

   ```text
   Prüfe das Wiki nach CLAUDE.md (lint) und sag mir, was nicht stimmt.
   ```

Die KI fragt nach, bevor sie Dateien ändert. Lesen Sie mit, was sie vorschlägt.

> [!TIP]
> Für Claude Code gibt es auch eine Erweiterung für VS Code: links auf das Symbol mit den vier Kästchen (Erweiterungen) klicken und „Claude Code“ suchen. Dann arbeiten Sie in einem Chatfenster statt im Terminal.

### Weg C: Lassen Sie sich von der KI anleiten

Sie müssen das nicht allein herausfinden. Fragen Sie eine KI im Chat, zum Beispiel:

```text
Ich bin Anfängerin und habe noch nie ein Terminal benutzt. Mein Rechner ist ein
Windows-Laptop. Erkläre mir Schritt für Schritt, wie ich VS Code und Claude Code
installiere und einen Ordner mit Markdown-Dateien öffne. Warte nach jedem Schritt,
bis ich „fertig“ schreibe.
```

### Ein eigenes Second Brain bauen

Sie wollen so ein Wiki für ein anderes Thema? Dann brauchen Sie drei Dinge:

1. einen Ordner `raw/` mit Ihren Quellen,
2. eine Regeldatei wie [`CLAUDE.md`](CLAUDE.md), die der KI sagt, wie das Wiki aussehen soll,
3. die Vorlage [`llm_wiki_prompt.md`](llm_wiki_prompt.md). Geben Sie sie der KI zu Beginn.

Das Video zeigt den ganzen Weg vom Anfang bis zum fertigen Wiki:
**[Second Brain mit KI bauen: Der komplette Workshop (YouTube)](https://youtu.be/jkEIP4drcvs)**.
Die Begleitseite mit dem Startprompt: <https://ki-business-agenten.de/second-brain>

---

## Aufbau des Repos

| Ordner / Datei | Inhalt |
|---|---|
| `praesentation/` | Folien der Schulung (PowerPoint und HTML) |
| `wiki_pflegebegutachtung/` | Das Wiki, von der KI geschrieben |
| `raw/` | Rohquellen, unverändert. Die KI liest sie nur. |
| `CLAUDE.md` | Regelwerk für die KI. `AGENTS.md` (Codex) und `GEMINI.md` (Gemini) verweisen darauf. |
| `index.md`, `log.md` | Inhaltsverzeichnis und Tagebuch des Wikis |
| `statistiken/` | Zahlen aus den Quellen als CSV-Tabellen |
| `tools/` | Kleine Skripte (siehe unten) |
| `design/` | Frei verfügbare Gestaltungsvorlage für die Folien |
| `index.html`, `.nojekyll` | Startseite für die Online-Fassung (GitHub Pages), leitet zur Präsentation weiter |
| `llm_wiki_prompt.md`, `video_anleitung/` | Vorlage und Video zum Nachbauen |

<details>
<summary>Skripte für Fortgeschrittene</summary>

Python 3, im Projektordner ausführen:

```
python3 tools/wiki_index.py       # index.md neu bauen
python3 tools/wiki_lint.py        # tote Links, verwaiste Seiten, fehlende Kopfdaten
python3 tools/urteile_katalog.py  # Katalog aller Urteile neu bauen
```

PowerPoint-Fassung aus der HTML-Präsentation neu bauen (Mac, braucht Node.js und Google Chrome):

```
cd tools/pptx_export && npm install && ./pptx_bauen.sh
```

</details>

## Was im Repo ist – und was nicht

**Im Repo:** Der Ordner `raw/` enthält ausschließlich Quellen, die öffentlich zugänglich sind.
Woher sie stammen, steht im Wiki auf den Quellen-Seiten (`wiki_pflegebegutachtung/quellen/`).

**Nicht im Repo:** Die Ordner `raw/secret/` (interne Unterlagen) und `raw/dummy_gutachten/` (anonymisierte bzw. synthetische Beispielgutachten) habe ich bewusst nicht veröffentlicht.
Ihre **Inhalte** sind im Wiki zusammengefasst. Die Fälle heißen neutral „Frau P.“, „Herr P.“ und „Fall 01“ bis „Fall 04“.

**Eigene Dateien ergänzen:** Auf Ihrem eigenen Rechner können Sie in `raw/` alles ablegen, was Ihnen hilft, zum Beispiel Kursunterlagen, eigene Notizen oder anonymisierte Gutachten aus Ihrer Beratung.
Danach lassen Sie die KI einen Ingest machen (siehe Abschnitt 4). So wächst Ihr eigenes Second Brain.

> [!CAUTION]
> Wenn Sie Ihre Fassung später selbst auf GitHub oder anderswo veröffentlichen: Legen Sie private Dateien in einen eigenen Ordner, zum Beispiel `raw/privat/`, und tragen Sie diesen Ordner in die Datei `.gitignore` ein. Dann wird er nicht mit hochgeladen.
> Prüfen Sie außerdem die Wiki-Seiten: Dort dürfen keine Namen, Geburtsdaten, Adressen oder Versichertennummern stehen.

## Wichtiger Hinweis

Das Wiki ist Lernmaterial, keine Rechtsberatung. Es kann Fehler enthalten.
Jede Aussage hat einen Beleg, damit man nachprüfen kann. Maßgeblich sind immer die Originaltexte der Begutachtungs-Richtlinien und des SGB XI.
Das PNOG hat der Bundestag am 11.12.2026 beschlossen. In Kraft ist es erst nach Bundesrat und Verkündung im Bundesgesetzblatt (geplant: 1. Januar 2027).

## Lizenz: frei nutzen und erweitern

Meine eigenen Inhalte stehen unter der Lizenz **[CC BY 4.0](LICENSE)**. Das betrifft das Wiki, die Präsentation, `CLAUDE.md`, die Statistik-Tabellen und die Skripte.

Das heißt: Sie dürfen alles herunterladen, kopieren, verändern und weitergeben, auch beruflich.
Nutzen Sie das Wiki als Startpunkt für Ihr eigenes Second Brain in der Pflegeberatung und bauen Sie es weiter aus.
Die einzige Bedingung: Nennen Sie die Quelle, zum Beispiel so:

```text
Grundlage: „Pflegebegutachtung – Second Brain“ von Christian Kolb,
https://github.com/goldikolb/pflegebegutachtung_schulung, Lizenz CC BY 4.0
```

**Nicht** unter dieser Lizenz stehen die fremden Dateien im Ordner `raw/`. Dazu gehören die Begutachtungs-Richtlinien, Berichte, Studien und Unterlagen des Medizinischen Dienstes.
Für sie gelten die Rechte der jeweiligen Herausgeber. Das gilt auch für die drei Diagramme aus der WIdO-Studie in der Präsentation (`praesentation/assets/img/wido-abb*.png`, © WIdO 2026); sie sind dort als Zitat mit Quellenangabe eingebunden. Die Schrift DM Sans steht unter der SIL Open Font License (`praesentation/assets/fonts/OFL.txt`).

## Autor

**Christian Kolb**. Fragen und Hinweise auf Fehler gerne über [Issues](https://github.com/goldikolb/pflegebegutachtung_schulung/issues) hier auf GitHub.
