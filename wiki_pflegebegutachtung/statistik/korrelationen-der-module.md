---
typ: statistik
titel: Korrelationen der Module
kurz: Welche Module und Kriterien zusammenhängen – als Zahl (WIdO, Daten 2024) und als Plausibilitätsregeln der Qualitätssicherung (Dokument „Korrelationen“, 2020).
stand: 2026-12-07
quellen: [raw/secret/Korrelationen.pdf, raw/studien/wido_pflegebegutachtung.pdf]
tags: [statistik, module, korrelation, plausibilitaet, qualitaetssicherung, widerspruch]
pnog: nein
---

# Korrelationen der Module

## Kurz gesagt

Die Module des Begutachtungsinstruments sind nicht unabhängig voneinander. Wer in der Mobilität eingeschränkt ist, ist es meist auch in der Selbstversorgung. Zwei Quellen zeigen das auf verschiedene Weise: Die WIdO-Studie misst den Zusammenhang als **Zahl** (WIdO 2026, S. 24). Das Dokument „Korrelationen“ nennt **inhaltliche Regeln**: Wenn Kriterium A eingeschränkt ist, muss oder sollte auch Kriterium B eingeschränkt sein (Korrelationen, S. 1–9). Diese Regeln sind ein starkes Werkzeug, um ein Gutachten auf Widersprüche zu prüfen.

## Was ist eine Korrelation?

- Eine Korrelation beschreibt, wie stark zwei Größen zusammen auftreten.
- Die Stärke wird als Zahl zwischen 0 und 1 angegeben. 0 heißt: kein Zusammenhang. 1 heißt: vollständiger Zusammenhang.
- Beispiel: Körpergröße und Schuhgröße hängen stark zusammen. Große Menschen haben meist große Füße. Aber nicht immer.
- Wichtig: Eine Korrelation sagt, **dass** zwei Dinge zusammen auftreten. Sie sagt nicht, **warum**.

Im Wiki hat das Wort zwei Bedeutungen:

| Bedeutung | Quelle | Ebene |
|---|---|---|
| Statistische Korrelation (eine Zahl) | WIdO 2026, S. 24, Abb. 6 | ganze Module |
| Inhaltlicher Zusammenhang (eine Regel) | Korrelationen, S. 1–9 | einzelne Kriterien |

## Teil 1: Der Zusammenhang als Zahl (WIdO)

Datengrundlage: MD-Begutachtungsdaten von AOK-Versicherten aus dem Jahr 2024. Gemessen wird der Zusammenhang der Modulpunkte (WIdO 2026, S. 24, Abb. 6).

| | Modul 1 | Modul 2 | Modul 3 | Modul 4 | Modul 5 |
|---|---|---|---|---|---|
| **Modul 2** | 0,53 | | | | |
| **Modul 3** | 0,11 | 0,37 | | | |
| **Modul 4** | 0,84 | 0,72 | 0,29 | | |
| **Modul 5** | 0,41 | 0,32 | 0,17 | 0,46 | |
| **Modul 6** | 0,67 | 0,86 | 0,38 | 0,82 | 0,42 |

(WIdO 2026, S. 24, Abb. 6; die Werte sind in der Abbildung beschriftet. CSV: `statistiken/wido_modulkorrelationen.csv`)

### Die Zahlen in Worten

| Stärke | Modulpaare | Bedeutung |
|---|---|---|
| Sehr stark (über 0,8) | Modul 2 und 6 (0,86), Modul 1 und 4 (0,84), Modul 4 und 6 (0,82) | Diese Module steigen fast immer gemeinsam. |
| Stark (0,6 bis 0,8) | Modul 2 und 4 (0,72), Modul 1 und 6 (0,67) | Deutlicher Zusammenhang. |
| Mittel (0,4 bis 0,6) | Modul 1 und 2 (0,53), Modul 4 und 5 (0,46), Modul 5 und 6 (0,42), Modul 1 und 5 (0,41) | Erkennbarer Zusammenhang mit vielen Ausnahmen. |
| Schwach (unter 0,4) | alle Paare mit Modul 3 (0,11 bis 0,38), Modul 2 und 5 (0,32) | Kaum gemeinsamer Verlauf. |

(Die Einteilung in Stufen ist eine eigene Lesehilfe. Sie steht nicht in der Studie.)

Merksätze:

- **Mobilität und Selbstversorgung gehören zusammen** (0,84). Siehe [[modul-1-mobilitaet]] und [[modul-4-selbstversorgung]].
- **Kognition und Alltagsgestaltung gehören zusammen** (0,86). Siehe [[modul-2-kognition-kommunikation]] und [[modul-6-alltagsleben]].
- **Modul 3 steht für sich.** Verhaltensweisen und psychische Problemlagen hängen nur schwach mit den anderen Modulen zusammen, am wenigsten mit der Mobilität (0,11). Siehe [[modul-3-verhalten-psyche]].
- **Modul 5 hängt mit allem nur mittel bis schwach zusammen.** Siehe [[modul-5-krankheit-therapie]].

### Wozu die Studie die Zahlen braucht

Die Studie hat Gutachten am Computer simuliert. Damit die Simulation realistisch ist, hat sie diese Zusammenhänge eingebaut (WIdO 2026, S. 12). Viele theoretisch mögliche Punktkombinationen kommen in der Wirklichkeit wegen dieser Zusammenhänge gar nicht vor (WIdO 2026, S. 23). Das Ergebnis der Simulation steht auf [[schwellenwert-effekt]].

## Teil 2: Der Zusammenhang als Regel (Dokument „Korrelationen“)

### Was ist das für ein Dokument?

- Titel: „Hinweise bzw. sehr naheliegende Korrelationen“. Verfasser: „Qualitätsteam Pflegebegutachtung“. Stand: Oktober 2020. Umfang: 9 Seiten (Korrelationen, S. 1).
- Es ist eine interne Arbeitshilfe, keine Statistik. Es enthält keine Prozentzahlen.
- Es listet bewusst nur Punkte auf, die sich „insbesondere in der Widerspruchbegutachtung als sehr häufige Fehlerquellen herauskristallisiert haben“ (Korrelationen, S. 1).
- Die Liste ist nicht abschließend. Grundsätzlich hängen alle Kriterien und Module „mehr oder weniger“ zusammen. Die Zusammenhänge sind in den Begutachtungs-Richtlinien erläutert (Korrelationen, S. 1).
- Das Dokument ist nicht öffentlich. Details: [[quelle-korrelationen]].

> [!warning] Stand beachten
> Das Dokument ist von Oktober 2020. Maßgeblich für die fachliche Bewertung ist die BRi 2026. Die Nummern der Kriterien bitte mit den Modulseiten abgleichen.

### Die drei Stufen

| Stufe | Bedeutung | Beleg |
|---|---|---|
| **eindeutig** | Im zweiten Kriterium muss mindestens „überwiegend selbständig“ bzw. „Fähigkeit größtenteils vorhanden“ gewertet werden. Eine stärkere Einschränkung ist je nach Fall möglich. | Korrelationen, S. 1 |
| **sehr naheliegend** | Eine Wertung ist zu erwarten. Fehlt sie, muss das Gutachten den Grund nennen (die vorhandene Fähigkeit beschreiben). | Korrelationen, S. 1 und S. 3 |
| **prüfen** | Der Zusammenhang ist möglich. Er ist im Einzelfall zu prüfen. | Korrelationen, S. 7 und S. 9 |

### Regeln aus Modul 1 (Mobilität)

| Wenn eingeschränkt … | … dann | Stufe | Begründung |
|---|---|---|---|
| 4.1.1 Positionswechsel im Bett | 4.6.2 Ruhen und Schlafen | eindeutig | Das Aufrichten aus dem Liegen gehört zum Aufstehen und Zu-Bett-Gehen. |
| 4.1.2 Halten einer stabilen Sitzposition | 4.4.10 Benutzung einer Toilette oder eines Toilettenstuhls | eindeutig | Zum Toilettengang gehört das Sitzen. |
| 4.1.3 Umsetzen | 4.4.10 Benutzung einer Toilette | eindeutig | Aufstehen und Hinsetzen gehören dazu. |
| 4.1.3 Umsetzen | 4.6.2 Ruhen und Schlafen | eindeutig | Aufstehen und Hinsetzen sind Teil des Zu-Bett-Gehens. |
| 4.1.4 Fortbewegung im Wohnbereich | 4.4.10 Benutzung einer Toilette | eindeutig | Der Weg zur Toilette gehört dazu, auch mit Rollstuhl. |
| 4.1.4 Fortbewegung im Wohnbereich | 4.6.2 Ruhen und Schlafen | sehr naheliegend | Hilfe beim nächtlichen Toilettengang. Ausnahme: Ein Toilettenstuhl wird nachts selbständig genutzt. Das muss dann im Gutachten stehen. |
| Modul 1 allgemein | Modul 4 | sehr naheliegend | In Modul 4 liegt dann keine vollständige Selbständigkeit mehr vor, z. B. bei 4.4.4 Duschen und Baden. |

(Korrelationen, S. 1–2)

### Regeln aus Modul 2 (kognitive und kommunikative Fähigkeiten)

| Wenn eingeschränkt … | … dann | Stufe | Begründung |
|---|---|---|---|
| 4.2.3 Zeitliche Orientierung | 4.6.1 Gestaltung des Tagesablaufs | eindeutig | Es sind mindestens Erinnerungen im Tagesablauf nötig, z. B. an Termine. |
| 4.2.3 Zeitliche Orientierung | 4.6.4 In die Zukunft gerichtete Planungen | eindeutig | Es sind mindestens Erinnerungen an die eigene Planung nötig. |
| 4.2.3 Zeitliche Orientierung | 4.6.6 Kontaktpflege außerhalb des direkten Umfelds | sehr naheliegend | Probleme mit Terminen betreffen meist auch Verabredungen. Nicht zwingend. |
| 4.2.4 Erinnern an wesentliche Ereignisse | 4.6.1, 4.6.4, 4.6.6 | sehr naheliegend | Ohne Wertung dort muss die vorhandene Fähigkeit im Gutachten stehen. |
| 4.2.5 Steuern von mehrschrittigen Alltagshandlungen | Modul 4, besonders 4.4.1 bis 4.4.4 | sehr naheliegend | Je größer die Störung in 4.2.5, desto größer die Einschränkung in Modul 4. |
| 4.2.6 Treffen von Entscheidungen im Alltag | 4.6.1 Gestaltung des Tagesablaufs | eindeutig | Wer nicht entscheiden kann, kann den Tag nicht selbst gestalten. |
| 4.2.6 Treffen von Entscheidungen im Alltag | 4.6.4 In die Zukunft gerichtete Planungen | eindeutig | „Man kann nicht selbst planen, wenn man nicht selbst Entscheidungen treffen kann.“ |
| 4.2.6 Treffen von Entscheidungen im Alltag | 4.2.7 Verstehen von Sachverhalten | sehr naheliegend | Ausnahmen sind denkbar (z. B. Kinder mit ADHS, psychische Erkrankungen). Dann ist eine Begründung nötig. |
| 4.2.6 Treffen von Entscheidungen im Alltag | 4.6.6 Kontaktpflege | sehr naheliegend | Nicht zwingend. |
| 4.2.7 Verstehen von Sachverhalten und Informationen | 4.2.6 Treffen von Entscheidungen | eindeutig | Wer Sachverhalte nicht erfasst, kann nur eingeschränkt entscheiden. |
| 4.2.7 Verstehen von Sachverhalten und Informationen | 4.6.1 und 4.6.4 | eindeutig | Ohne Verstehen keine eigene Tagesgestaltung und keine Planung. |
| 4.2.7 Verstehen von Sachverhalten und Informationen | 4.6.6 Kontaktpflege | sehr naheliegend | Nicht zwingend. |
| 4.2.10 Verstehen von Aufforderungen | 4.2.11 Beteiligen an einem Gespräch | eindeutig | Wer Aufforderungen nicht versteht, nimmt auch Gesprächsinhalte nicht auf. |
| 4.2.11 Beteiligen an einem Gespräch | 4.2.10 Verstehen von Aufforderungen | sehr naheliegend | Ausnahme: Einfache Aufforderungen werden verstanden, aber wegen Schwerhörigkeit klappt das Gruppengespräch nicht. |
| 4.2.10 oder 4.2.11 (wegen kommunikativer oder kognitiver Defizite) | 4.6.1, 4.6.4, 4.6.5, 4.6.6 | prüfen | |

(Korrelationen, S. 3–7)

> [!example] Beispiel für einen Widerspruch im Gutachten
> In 4.2.5 steht „Fähigkeit in geringem Maße vorhanden“. In Modul 4 ist aber alles nur mit „überwiegend selbständig“ bewertet. Das Dokument nennt das „nicht nachvollziehbar“ (Korrelationen, S. 4).

### Regeln aus Modul 3 (Verhaltensweisen und psychische Problemlagen)

| Wenn gewertet … | … dann | Stufe | Begründung |
|---|---|---|---|
| 4.3.11 Antriebslosigkeit bei depressiver Stimmungslage | Modul 4: keine vollständige Selbständigkeit mehr | eindeutig | Wer regelmäßig und auf Dauer antriebslos ist, bringt nicht täglich genug Eigeninitiative für alle Verrichtungen auf. |
| 4.3.11 Antriebslosigkeit bei depressiver Stimmungslage | Modul 6: keine vollständige Selbständigkeit mehr | eindeutig | wie oben |

Theoretische Ausnahme: Die Antriebslosigkeit tritt seltener als einmal pro Woche auf. Praktisch ist das sehr unwahrscheinlich (Korrelationen, S. 8).

### Regeln zu Modul 5 (krankheits- und therapiebedingte Anforderungen)

| Wenn gewertet … | … dann | Stufe | Begründung |
|---|---|---|---|
| Kognitive Einschränkungen in Modul 2 und/oder Einschränkungen in Modul 3 | Modul 5 | sehr naheliegend | Ist die Person in Modul 5 trotzdem selbständig, muss das Gutachten den Grund erläutern. |
| Wie oben, und es gibt eine ärztlich angeordnete Diät oder Verhaltensvorschrift | 4.5.16 (Diät oder Verhaltensvorschrift) | prüfen (sehr naheliegend) | Die Einsichtsfähigkeit ist in jedem Fall zu prüfen. |

(Korrelationen, S. 9)

Beispiel für eine nachvollziehbare Erläuterung: Die Medikamenteneinnahme ist als täglicher Routineablauf noch präsent und wird nach Angaben der Pflegeperson eigenständig durchgeführt (Korrelationen, S. 9).

### Was im Dokument fehlt

- Es gibt keine eigenen Abschnitte, die von Modul 4 oder Modul 6 ausgehen. Diese Module sind nur Ziel der Regeln.
- Es gibt keine Zahlen dazu, wie oft die Fehler vorkommen.

## Passen die beiden Quellen zusammen?

Ja. Die Regeln der Qualitätssicherung zeigen in dieselbe Richtung wie die gemessenen Zahlen:

| Regel im Dokument „Korrelationen“ | Gemessener Zusammenhang (WIdO 2026, S. 24) |
|---|---|
| Modul 1 → Modul 4 (Toilette, Duschen) | 0,84 |
| Modul 2 → Modul 6 (Tagesablauf, Planung, Kontakte) | 0,86 |
| Modul 2 (4.2.5) → Modul 4 | 0,72 |
| Modul 1 → Modul 6 (4.6.2 Ruhen und Schlafen) | 0,67 |
| Modul 2 und 3 → Modul 5 | 0,32 und 0,17 |

Auffällig ist die letzte Zeile: Das Dokument hält eine Wertung in Modul 5 bei kognitiven oder psychischen Einschränkungen für „sehr naheliegend“. In den Daten ist der Zusammenhang aber schwach. Beide Quellen erklären das nicht. Das ist ein Hinweis, Modul 5 bei Menschen mit kognitiven Einschränkungen besonders genau zu prüfen. Das passt zum Fall [[fall-frau-p-widerspruch]], in dem der Widerspruch unter anderem mit Modul 5 begründet wird (Fall Frau P., Widerspruchsschreiben).

## Für die Beratung

1. **Das Gutachten quer lesen.** Nicht nur Modul für Modul prüfen, sondern die Module miteinander vergleichen. Siehe [[gutachten-pruefen-checkliste]].
2. **Die „eindeutigen“ Paare zuerst prüfen.** Ist 4.1.3, 4.1.4, 4.2.3, 4.2.6, 4.2.7 oder 4.3.11 eingeschränkt, aber das Partner-Kriterium steht auf „selbständig“? Dann ist das ein konkreter, gut begründbarer Einwand.
3. **Nach der Begründung suchen.** Bei „sehr naheliegenden“ Paaren darf die Wertung fehlen. Dann muss das Gutachten aber die vorhandene Fähigkeit beschreiben. Fehlt diese Erklärung, ist das ein Ansatzpunkt.
4. **Im Widerspruch mit dem Inhalt argumentieren, nicht mit der Zahl.** Also: „Wer sich nicht selbst umsetzen kann, kann auch die Toilette nicht selbständig benutzen.“ Nicht: „Die Korrelation beträgt 0,84.“ Siehe [[widerspruch-schreiben]].
5. **Die Regeln gelten in beide Richtungen.** Sie können auch zeigen, dass eine hohe Wertung in einem Modul nicht zum Rest passt.
6. **Kleine Änderung, große Wirkung.** Knapp unter einer Schwelle kann eine einzige zusätzliche Modulstufe den Pflegegrad ändern (WIdO 2026, S. 14). Siehe [[schwellenwert-effekt]].
7. Das Dokument ist intern und von 2020. Im Widerspruch nicht das Dokument zitieren, sondern die BRi 2026 und den Sachverhalt.

Häufige Fehler je Modul: [[haeufige-bewertungsfehler]].

## Verwandte Seiten

- [[schwellenwert-effekt]]
- [[gutachten-pruefen-checkliste]]
- [[haeufige-bewertungsfehler]]
- [[widerspruch-schreiben]]
- [[fall-frau-p-widerspruch]]
- [[f4-module-im-gutachten]]
- [[modul-1-mobilitaet]], [[modul-2-kognition-kommunikation]], [[modul-3-verhalten-psyche]], [[modul-4-selbstversorgung]], [[modul-5-krankheit-therapie]], [[modul-6-alltagsleben]]
- [[qualitaetssicherung-kqp]]
- [[quelle-korrelationen]]
- [[quelle-wido-studie]]

## Quellen

- Korrelationen: „Hinweise bzw. sehr naheliegende Korrelationen“, Qualitätsteam Pflegebegutachtung, Stand Oktober 2020, S. 1–9 (`raw/secret/Korrelationen.pdf`, nicht öffentlich).
- [WIdO 2026](../../raw/studien/wido_pflegebegutachtung.pdf), S. 12 (Simulation), S. 14, S. 23 (Qualität der Simulation), S. 24 (Abb. 6).
- CSV: `statistiken/wido_modulkorrelationen.csv`.
