---
typ: statistik
titel: Widerspruchsstatistik
kurz: Alle Zahlen zu Widersprüchen aus WIdO-Studie und MD-Reports – und was diese Quellen nicht enthalten (Anzahl, Erfolgsquote, Zeitreihe).
stand: 2026-12-07
quellen: [raw/studien/wido_pflegebegutachtung.pdf, raw/md_bund/reports/report_pflegegutachten.pdf, raw/md_bund/reports/report_pflegegutachten_2026.pdf]
tags: [statistik, widerspruch, wido, md-report]
pnog: nein
---

# Widerspruchsstatistik

## Kurz gesagt

Die vorhandenen Quellen enthalten nur **eine** Auswertung zu Widersprüchen: die Widerspruchsquote nach Gesamtpunktzahl für AOK-Versicherte 2024 (WIdO 2026, S. 26, Abb. 10). Die beiden MD-Reports enthalten **keine** Zahlen zu Widersprüchen. Anzahl, Erfolgsquote und Zeitreihe der Widersprüche fehlen in allen drei Quellen.

## Was die Quellen enthalten – Übersicht

| Kennzahl | WIdO 2026 | MD-Report 2025 (Daten 2024) | MD-Report 2026 (Daten 2025) |
|---|---|---|---|
| Anzahl der Widersprüche | nicht enthalten | nicht enthalten | nicht enthalten |
| Widerspruchsquote insgesamt | nicht enthalten | nicht enthalten | nicht enthalten |
| Widerspruchsquote nach Punktzahl | ja, nur als Abbildung (S. 26) | nicht enthalten | nicht enthalten |
| Ergebnis der Widerspruchsbegutachtung (Erfolgsquote) | nicht enthalten | nicht enthalten | nicht enthalten |
| Zeitreihe | nicht enthalten (nur 2024) | nicht enthalten | nicht enthalten |
| Unterschied nach Antragsart oder Begutachtungsart | nicht enthalten | nicht enthalten | nicht enthalten |

In beiden MD-Reports kommt das Wort „Widerspruch“ nicht vor (MD-Report 2025 und MD-Report 2026, jeweils gesamter Text S. 1–34).

> [!warning] Offen
> Für die Schulung fehlen: Zahl der Widersprüche pro Jahr, Anteil erfolgreicher Widersprüche, Dauer der Widerspruchsverfahren. Dafür wird eine weitere Quelle gebraucht. Bis dahin keine Erfolgsquote nennen.

## Widerspruchsquote nach Gesamtpunktzahl (WIdO)

### Aussage im Text

- Die Widerspruchsquote steigt innerhalb der Pflegegrade mit zunehmender Punktzahl an.
- Kurz vor dem Schwellenwert erreicht sie ihr Maximum.
- Anschließend fällt sie um mehrere Prozentpunkte ab.

(WIdO 2026, S. 11; Datengrundlage: MD-Begutachtungsdaten 2024 von AOK-Versicherten, Erstbegutachtungen und Höherstufungen)

Die Studie nennt als Rahmen: Gegen den Bescheid kann innerhalb eines Monats Widerspruch eingelegt werden. Es gibt keine Karenzzeit für einen neuen Antrag (WIdO 2026, S. 11). Zum Verfahren siehe [[widerspruchsverfahren]].

### Werte aus Abbildung 10

Die Studie nennt keine Zahlen im Text. Die folgenden Werte sind aus der Abbildung abgelesen (digitalisiert, ca. ±0,2 Prozentpunkte). Sie sind Näherungswerte.

**Je Pflegegrad: Anfang und Ende**

| Bereich | Punktwerte | Quote am Anfang | Quote am Ende (letzter Wert vor der nächsten Schwelle) |
|---|---|---|---|
| kein Pflegegrad | 0 bis 11,25 | ca. 9 % (bei 0 Punkten) | ca. 16,5 % (bei 11,25) |
| Pflegegrad 1 | 12,5 bis 26,25 | ca. 7 % (bei 12,5) | ca. 15,5 % (bei 26,25) |
| Pflegegrad 2 | 27,5 bis 46,25 | ca. 1,5 % (bei 27,5) | ca. 11 % (bei 46,25) |
| Pflegegrad 3 | 47,5 bis 68,75 | ca. 0,7 % (bei 47,5) | ca. 10,5 % (bei 68,75) |
| Pflegegrad 4 | 70 bis 88,75 | ca. 0,3 % (bei 70) | ca. 7 % (bei 87,5) |
| Pflegegrad 5 | 90 bis 100 | ca. 0 % | ca. 0 % |

(WIdO 2026, S. 26, Abb. 10; Werte aus der Abbildung abgelesen)

**Verlauf innerhalb von Pflegegrad 1 (abgelesen)**

| Punkte | 12,5 | 13,75 | 15 | 17,5 | 20 | 22,5 | 23,75 | 25 | 26,25 |
|---|---|---|---|---|---|---|---|---|---|
| Quote ca. | 6,8 % | 6,7 % | 7,4 % | 7,3 % | 8,7 % | 10,2 % | 12,1 % | 13,3 % | 15,5 % |

Alle Punktwerte stehen in `statistiken/wido_widerspruchsquote_2024.csv`.

### Wie belastbar sind diese Werte?

| Punkt | Bewertung |
|---|---|
| Richtung des Effekts (Anstieg bis zur Schwelle, dann Abfall) | Gut belegt. Steht im Text und in der Abbildung. |
| Einzelne Prozentwerte | Nur aus der Abbildung abgelesen. Auf Folien immer mit „ca.“ angeben. |
| Begriff | Die Achse heißt „Anteil der Folgewidersprüche“. Die Studie definiert das nicht. |
| Geltungsbereich | Nur AOK-Versicherte, nur 2024, nur Erstbegutachtungen und Höherstufungen. |
| Seltene Punktwerte | Bei wenigen Fällen schwankt die Quote stark (z. B. 85 bis 88,75 Punkte). |
| Erfolg | Keine Aussage. Die Quote zeigt, wie oft widersprochen wird, nicht wie oft mit Erfolg. |

### Eigene Überschlagsrechnung: Wo entstehen die meisten Widersprüche?

> [!example] Nicht aus der Studie
> Diese Rechnung verbindet zwei abgelesene Kurven (Abb. 2 und Abb. 10). Sie zeigt nur Größenordnungen.

| Bereich | Anteil an allen Fällen | Mittlere Quote | Anteil an allen Widersprüchen |
|---|---|---|---|
| kein Pflegegrad | ca. 9 % | ca. 10 % | ca. ein Viertel |
| Pflegegrad 1 | ca. 16 % | ca. 8 % | ca. ein Drittel |
| Pflegegrad 2 | ca. 30 % | ca. 3 % | ca. ein Viertel |
| Pflegegrad 3 | ca. 25 % | ca. 2 % | ca. ein Siebtel |
| Pflegegrad 4 | ca. 13 % | ca. 1 % | wenige Prozent |
| Pflegegrad 5 | ca. 6 % | ca. 0 % | fast keine |

- Über alle Punktwerte ergibt sich eine Quote von grob 4 %.
- Die zwei Punktwerte direkt unter den Schwellen machen zusammen nur ca. 2 % aller Fälle aus. Dort ist die Quote hoch (ca. 12 %), die Zahl der Widersprüche aber klein.
- Mehr als die Hälfte aller Widersprüche kommt aus „kein Pflegegrad“ und Pflegegrad 1.

## Was sich aus den MD-Reports indirekt ablesen lässt

Die MD-Reports nennen keine Widersprüche. Zwei Zahlen zeigen aber, wie viele Begutachtungen mit einem Ergebnis enden, das zu Widersprüchen führen kann:

| Kennzahl | Daten 2024 | Daten 2025 | Quelle |
|---|---|---|---|
| Alle Begutachtungen: nicht pflegebedürftig | 9,8 % | 11,4 % | MD-Report 2025, S. 12; MD-Report 2026, S. 12 |
| Erstbegutachtungen: nicht pflegebedürftig | 18,5 % | 21,3 % | MD-Report 2025, S. 12; MD-Report 2026, S. 12 |
| Höherstufungsantrag: Pflegegrad bleibt gleich | 25,7 % | 30 % | MD-Report 2025, S. 13; MD-Report 2026, S. 13 |
| Höherstufungsantrag: niedrigerer Pflegegrad | 0,9 % | 1 % | MD-Report 2025, S. 13; MD-Report 2026, S. 13 |

Mehr dazu: [[begutachtungsstatistik]].

## Für die Beratung

- Keine Erfolgsquote nennen. Die Quellen geben keine her.
- Die Sägezahn-Kurve erklärt, warum viele Ratsuchende knapp unter einer Schwelle Widerspruch einlegen. Sie sagt nichts über die Erfolgsaussicht im Einzelfall.
- Die meisten Widersprüche entstehen bei Ablehnung und bei Pflegegrad 1. Hier ist gute Erklärung des Bescheids besonders wichtig.
- Praktische Schritte: [[gutachten-pruefen-checkliste]], [[widerspruch-schreiben]], [[fall-frau-p-widerspruch]].

## Verwandte Seiten

- [[schwellenwert-effekt]]
- [[widerspruchsverfahren]]
- [[widerspruch-schreiben]]
- [[begutachtungsstatistik]]
- [[versichertenbefragung]]
- [[quelle-wido-studie]]
- [[quelle-md-report-pflegegutachten]]

## Quellen

- [WIdO 2026](../../raw/studien/wido_pflegebegutachtung.pdf), S. 11 (Text zur Widerspruchsquote), S. 26 (Abb. 10), S. 9 (Abb. 2).
- [MD-Report 2025](../../raw/md_bund/reports/report_pflegegutachten.pdf) (Report Pflegebedürftigkeit 2025, Datenjahr 2024), S. 12–13.
- [MD-Report 2026](../../raw/md_bund/reports/report_pflegegutachten_2026.pdf) (Report Pflegebedürftigkeit 2026, Datenjahr 2025), S. 12–13.
- CSV: `statistiken/wido_widerspruchsquote_2024.csv`, `statistiken/wido_punkteverteilung_2024.csv`.
