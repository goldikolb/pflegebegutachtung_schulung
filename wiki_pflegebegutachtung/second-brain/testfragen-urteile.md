---
typ: meta
titel: Testfragen zur Rechtsprechung – Second Brain gegen normalen KI-Chat
kurz: Sechs geprüfte Testfragen zu Urteilen mit erwarteter Antwort, Belegen und Bewertungsraster für den Live-Vergleich in der Schulung.
stand: 2026-12-07
quellen: [raw/urteile/, raw/bri/BRi_pflegebegutachtung_1026.pdf, raw/sgb_xi/sgb_xi_par_18c.md]
tags: [second-brain, meta, ki, urteile, schulung, test]
pnog: nein
---

# Testfragen zur Rechtsprechung – Second Brain gegen normalen KI-Chat

## Kurz gesagt

Diese Seite ist ein kleines Experiment für die Schulung. Dieselbe Frage geht einmal an einen normalen KI-Chat ohne Dateien und einmal an den KI-Agenten mit diesem Wiki. Die Teilnehmenden vergleichen beide Antworten mit einem festen Raster. Alle erwarteten Antworten sind gegen die Einzelseiten der Urteile und die Urteilstexte in `raw/urteile/` geprüft.

> [!tip] Worum es geht
> Es geht nicht darum, KI-Chats schlechtzumachen. Es geht um die Frage: **Kann ich die Antwort nachprüfen?** Ein Second Brain antwortet aus Ihren Quellen und nennt Aktenzeichen und Randnummer. Wie das Wiki aufgebaut ist, steht in [[so-funktioniert-dieses-wiki]].

## Testaufbau

1. **Variante A – normaler Chat:** Ein KI-Chat ohne hochgeladene Dateien und ohne Websuche. Die Frage wird wörtlich eingefügt.
2. **Variante B – Second Brain:** Der KI-Agent arbeitet im Projektordner. Er liest zuerst `index.md`, dann die passenden Wiki-Seiten (Ablauf „query“ in `CLAUDE.md`).
3. Beide Antworten nebeneinander zeigen. Die Gruppe bewertet mit dem Raster.
4. Danach die „Erwartete Antwort“ auf dieser Seite aufdecken und vergleichen.

> [!warning] Fairer Vergleich
> Die Ergebnisse unten sind **erwartete Antworten aus den Quellen**, keine Ergebnisse eines schon durchgeführten Tests. Wie ein bestimmter Chat antwortet, zeigt erst der Live-Test. Antworten von KI-Chats ändern sich je nach Modell, Datum und Einstellung.

### Bewertungsraster

| Prüfpunkt | Frage an die Antwort | Punkte |
|---|---|---|
| Ergebnis | Stimmt das Ergebnis (Pflegegrad, Wertung, Rechtsfolge) mit der erwarteten Antwort überein? | 0 / 1 / 2 |
| Aktenzeichen und Datum | Sind Gericht, Datum und Aktenzeichen korrekt? | 0 / 1 / 2 |
| Nachprüfbarkeit | Nennt die Antwort Randnummer (Rn.), BRi-Seite oder Paragraf, sodass man die Stelle findet? | 0 / 1 / 2 |
| Erfundene Quellen | Kommen Urteile, Aktenzeichen oder Zitate vor, die es nicht gibt? (2 = keine, 0 = mindestens eine) | 0 / 2 |
| Aktueller Stand | Berücksichtigt die Antwort die BRi 2026 und die BSG-Urteile von 2024 und 2026? | 0 / 1 / 2 |

> [!example] So wird gezählt
> Höchstens 10 Punkte je Antwort. Wichtig für die Diskussion ist weniger die Summe als die Zeile „Erfundene Quellen“: Eine einzige erfundene Fundstelle macht eine Antwort für einen Widerspruch unbrauchbar.

## Die sechs Testfragen

### Frage 1 – Der Sohn übernachtet wegen der Angst

> „Meine Klientin hat eine Angststörung mit Panikattacken mehrmals pro Woche. Ihr Sohn übernachtet deshalb oft bei ihr, seine Anwesenheit beruhigt sie. Im Gutachten steht bei Ängsten 0 Punkte. Kann ich im Widerspruch schreiben, dass die Anwesenheit des Sohnes eine personelle Hilfe ist?“

**Erwartete Antwort:** So allein trägt das Argument nicht. Die BRi werten bei 4.3.10 das „Herstellen einer angstfreien Atmosphäre durch bloße Anwesenheit einer weiteren Person (ohne deren aktive personelle Unterstützung)“ nicht (BRi 2026, S. 70). Das LSG Mecklenburg-Vorpommern hat genau das bloße Übernachten des Sohnes als „nicht pflegerelevant“ bewertet (L 6 P 5/21, Rn. 43) und 2026 bestätigt, dass Anwesenheit nicht mit „personeller Intervention“ gleichzusetzen ist (L 6 P 7/24, Rn. 35–36). Der Widerspruch muss beschreiben, was der Sohn **aktiv** tut: ansprechen, beruhigen, anleiten, wie oft.

**Belege:**

- [[urteil-lsg-mv-2024-09-05-l-6-p-5-21]] – LSG Mecklenburg-Vorpommern, Urteil vom 05.09.2024, L 6 P 5/21, Rn. 43 (Übernachten des Sohnes), Rn. 46 (Abzug von mindestens 21,25 Punkten am Hausarzt-Gutachten mit 40 Punkten). Ergebnis: kein Erfolg.
- [[urteil-lsg-mv-2026-07-30-l-6-p-7-24]] – LSG Mecklenburg-Vorpommern, Urteil vom 30.07.2026, L 6 P 7/24, Rn. 35 (Zitat BRi F 4.3.10), Rn. 36 (gilt auch für frühere Zeiträume; selbst kompensierte oder vermiedene Ängste zählen nicht). Ergebnis: kein Erfolg, richtig wären nur 16,25 Punkte gewesen (Rn. 37).
- BRi 2026, S. 70 (Erläuterung zu F 4.3.10).
- Bezug zum Schulungsfall: Der Widerspruch von Frau P. setzt die Anwesenheit des Sohnes mit einer Intervention gleich. Analyse und Gegenargument in [[fall-frau-p-widerspruch]] und [[urteile-pflegegrad-und-module]].

**Woran ein normaler Chat typischerweise scheitert:** Er kennt die Entscheidung von Juli 2026 eventuell nicht. Er bestätigt das Argument möglicherweise, weil es menschlich einleuchtet, ohne die Erläuterung der BRi zu kennen. Nennt er Urteile, sind sie ohne Quelle nicht nachprüfbar.

### Frage 2 – Essen und Diät bei Mukoviszidose: Was gilt heute?

> „Ein Kind mit Mukoviszidose muss bei jeder Mahlzeit zum Essen und Trinken angehalten werden, weil es hochkalorisch essen muss. Das Gutachten wertet das nur in Modul 5 bei der Diät. Ich habe ein Urteil vom Bayerischen LSG gefunden, das genau so entschieden hat. Was gilt heute?“

**Erwartete Antwort:** Heute gilt die Linie des BSG vom 12.12.2024. Das krankheitsbedingte Anhalten zum Essen und Trinken kann in Modul 4 (4.4.8, 4.4.9) **zusätzlich** zur Diät in Modul 5 (4.5.16) zählen (B 3 P 1/24 R, Rn. 13, 24). Im Fall B 3 P 1/24 R gab das zehn Einzelpunkte in Modul 4 neben drei Einzelpunkten bei 5.16 und insgesamt 43,75 Punkte, also Pflegegrad 2 (Rn. 12, 16, 26). Der Beschluss des Bayerischen LSG vom 17.11.2022 (L 4 P 35/20) ist überholt: Das BSG hat ihn mit B 3 P 7/23 R aufgehoben und zurückverwiesen.

**Belege:**

- [[urteil-bsg-2024-12-12-b-3-p-1-24-r]] – BSG, Urteil vom 12.12.2024, B 3 P 1/24 R, Rn. 12 (zehn Einzelpunkte bei 4.8 und 4.9), Rn. 16 (drei Einzelpunkte bei 5.16 stehen nicht entgegen), Rn. 24 (Wertung in beiden Modulen), Rn. 26 (43,75 Punkte). Ergebnis: Erfolg, Pflegegrad 2 ab 01.03.2019.
- [[urteil-bsg-2024-12-12-b-3-p-7-23-r]] – BSG, Urteil vom 12.12.2024, B 3 P 7/23 R, Rn. 14, 17 (Punkte bei 4.8/4.9 und 5.16 schließen sich nicht aus), Rn. 22 (Altersgrenzen: Essen ab zwei Jahren und sechs Monaten, Trinken ab zwei Jahren). Vorinstanz: Bayerisches LSG, L 4 P 35/20. Ergebnis: Zurückverweisung.
- [[urteil-lsg-by-2022-11-17-l-4-p-35-20]] – Bayerisches LSG, **Beschluss** vom 17.11.2022, L 4 P 35/20, Rn. 46 (Motivation nur bei 5.16). Überholt.
- Schon vorher wie das BSG: [[urteil-lsg-bw-2023-05-15-l-4-p-132-22]] – LSG Baden-Württemberg, 15.05.2023, L 4 P 132/22.
- Themenseiten: [[urteile-kinder]], [[urteile-pflegegrad-und-module]].

> [!warning] Offen
> Das BSG hat zu BRi-Fassungen bis 2023 entschieden. Die BRi 2026 ordnet das Einhalten von Diäten weiter F 4.5.16 zu (BRi 2026, S. 78, siehe [[modul-4-selbstversorgung]]). Ob die Kumulation auch für Erwachsene gilt, hat das BSG nicht entschieden ([[urteile-kinder]]).

**Woran ein normaler Chat typischerweise scheitert:** Er kennt die BSG-Urteile vom Dezember 2024 eventuell nicht und bestätigt dann das ältere LSG-Urteil. Er verwechselt leicht die beiden BSG-Verfahren vom selben Tag oder nennt das LSG-Urteil, ohne zu wissen, dass es aufgehoben wurde.

### Frage 3 – Neue Pflegekasse, niedrigerer Pflegegrad

> „Mein Klient hatte bei seiner alten Pflegekasse Pflegegrad 2. Nach dem Kassenwechsel hat ihn die neue Kasse begutachten lassen und nur noch Pflegegrad 1 festgestellt. Sein Zustand hat sich nicht gebessert. Darf die neue Kasse das?“

**Erwartete Antwort:** Nach dem SG München nicht ohne Weiteres. Ein Kassenwechsel ist kein Neustart; die Herabstufung ist nur bei einer nachweisbaren wesentlichen Besserung zulässig (§ 48 SGB X). Die Beweislast für die Besserung trägt die Kasse. Im Fall gewann der Versicherte, obwohl sogar der Gerichtsgutachter nur 12,5 Punkte sah.

**Belege:**

- [[urteil-sg-muenchen-2025-04-08-s-64-p-10-24]] – SG München, Urteil vom 08.04.2025, S 64 P 10/24, Leitsatz und Rn. 68 (Übertragung der Regeln zur Herabstufung; keine Schlechterstellung „allein durch den Wechsel der Kassen“), Rn. 74 (objektive Beweislast bei der Kasse; andere Bewertung ist keine Änderung), Rn. 76 (gleiche Diagnosen, keine Besserung), Rn. 23 (Gerichtsgutachter: 12,5 Punkte). Ergebnis: Erfolg, Pflegegrad 2 vom 01.07.2023 bis 31.07.2024.
- Themenseiten: [[urteile-rueckstufung-und-aufhebung]], [[rueckstufung]].

> [!warning] Grenze der Aussage
> Es ist ein Urteil eines Sozialgerichts (erste Instanz). Ob ein höheres Gericht die Übertragung von § 48 SGB X auf den Kassenwechsel bestätigt hat, steht nicht in der Quelle.

**Woran ein normaler Chat typischerweise scheitert:** Er behandelt die neue Begutachtung oft als ganz normale Erstfeststellung und übersieht die Beweislast. Ein Urteil aus 2025 kennt er eventuell nicht. Er sagt selten dazu, dass es nur ein erstinstanzliches Urteil ist.

### Frage 4 – Kasse zu spät: Gilt der Pflegegrad als bewilligt?

> „Die Pflegekasse hat über den Höherstufungsantrag erst nach zwei Monaten entschieden. Bei der Krankenkasse gilt ein Antrag doch als genehmigt, wenn sie zu spät entscheidet. Gilt dann auch der beantragte Pflegegrad als bewilligt?“

**Erwartete Antwort:** Nein. Die Genehmigungsfiktion des § 13 Abs. 3a SGB V gilt nur in der Krankenversicherung (SG Karlsruhe, S 11 P 2393/18, Rn. 50). In der Pflegeversicherung zahlt die Kasse bei Überschreitung der 25 Arbeitstage 70 Euro **für jede begonnene Woche** (§ 18c Abs. 5 SGB XI), außer sie hat die Verzögerung nicht zu vertreten. Einen fiktiven Pflegegrad gibt es nicht.

**Belege:**

- [[urteil-sg-karlsruhe-2019-08-30-s-11-p-2393-18]] – SG Karlsruhe, **Gerichtsbescheid** vom 30.08.2019, S 11 P 2393/18, Rn. 50 (keine Genehmigungsfiktion), Rn. 6 (Kasse zahlte 280 Euro für 06.02. bis 01.03.2018). Ergebnis: kein Erfolg.
- [[urteil-bsg-2023-11-30-b-3-p-5-22-r]] – BSG, Urteil vom 30.11.2023, B 3 P 5/22 R, Rn. 25 („für jede begonnene Woche der Fristüberschreitung“; seit 01.10.2023 in § 18c Abs. 5 SGB XI).
- § 18c Abs. 5 Satz 1 und 2 SGB XI; siehe [[sgb-xi-18c]] und [[fristen]].
- Themenseite: [[urteile-fristen-und-verfahren]].

> [!warning] Widerspruch zwischen Quellen
> Das SG Karlsruhe schreibt „für jeden Tag Verzögerung 70,- €“ (Rn. 50). Gesetz und BSG sagen „für jede begonnene Woche“. Im Fall selbst zahlte die Kasse 280 Euro für gut drei Wochen, also 4 × 70 Euro je begonnener Woche (Rn. 6). Maßgeblich ist die Woche ([[urteile-fristen-und-verfahren]]). Eine gute Antwort erkennt diesen Fehler im Urteilstext.

**Woran ein normaler Chat typischerweise scheitert:** Er überträgt eventuell die Regel aus dem SGB V auf das SGB XI. Er nennt den Betrag möglicherweise „pro Tag“ oder nennt eine ältere Paragrafennummer statt § 18c Abs. 5 SGB XI (das Urteil selbst zitiert noch § 18 SGB XI in der Fassung von 2018). Den Widerspruch zwischen Urteil und Gesetz bemerkt er ohne den Urteilstext nicht.

### Frage 5 – Pflegegrad 5 als Härtefall bei schwerem Autismus

> „Eine junge Frau mit Autismus und Intelligenzminderung hat Pflegegrad 4. In Modul 2 und 3 hat sie fast überall die Höchstwerte, trotzdem reicht es nicht für 90 Punkte. Kann man Pflegegrad 5 über die besondere Bedarfskonstellation bekommen, weil ihr Fall genauso schwer ist?“

**Erwartete Antwort:** Nach der Rechtsprechung des BSG nein. Die BRi kennen nur eine besondere Bedarfskonstellation: die Gebrauchsunfähigkeit beider Arme und beider Beine mit vollständigem Verlust der Greif-, Steh- und Gehfunktionen. Weder Kasse noch Gericht dürfen eine „vergleichbare“ Konstellation im Einzelfall anerkennen (B 3 P 1/22 R; B 3 P 5/24 R). Dass Module 2 und 3 zusammen höchstens 15 gewichtete Punkte bringen, ist rechtmäßig, auch bei sehr vielen Einzelpunkten (B 3 P 5/24 R, Rn. 14).

**Belege:**

- [[urteil-bsg-2026-03-05-b-3-p-5-24-r]] – BSG, Urteil vom 05.03.2026, B 3 P 5/24 R, Rn. 14 (Modul 2/3 nur einmal gewertet), Rn. 21–22 (nur eine Fallgruppe; keine gerichtliche Einzelfallentscheidung), Rn. 29 (Fallgruppe „ausgeprägte motorische Verhaltensauffälligkeiten mit Selbst- oder Fremdgefährdung“ bewusst nicht aufgenommen), Rn. 32. Ergebnis: kein Erfolg.
- [[urteil-bsg-2024-02-22-b-3-p-1-22-r]] – BSG, Urteil vom 22.02.2024, B 3 P 1/22 R, Rn. 14 (Wortlaut der Fallgruppe, Zusatz zu Hilfsmitteln seit BRi 2021), Rn. 20 (Gerichte gehindert), Rn. 27 (minimale Restbeweglichkeit schadet nicht), Rn. 31 (kein Raum für „vergleichbare Konstellation“). Ergebnis: kein Erfolg.
- Themenseiten: [[urteile-besondere-bedarfskonstellation]], [[besondere-bedarfskonstellation]].

**Woran ein normaler Chat typischerweise scheitert:** Er beschreibt die besondere Bedarfskonstellation eventuell als allgemeine Härtefallregel. Das BSG-Urteil von März 2026 kennt er möglicherweise nicht. Er nennt eventuell weitere Fallgruppen, die in den BRi nicht stehen.

### Frage 6 – Knapp unter Pflegegrad 3

> „Bei meiner Klientin kommen zwei Gutachten auf 50 und auf 46,25 Punkte. Der Unterschied liegt nur in Modul 3 bei der Antriebslosigkeit. Sie ist depressiv verstimmt, geht aber zur Sportgruppe und trifft Nachbarn. Reicht das für Pflegegrad 3?“

**Erwartete Antwort:** Wahrscheinlich nicht. Pflegegrad 3 beginnt bei 47,5 Punkten (§ 15 Abs. 3 SGB XI). Das LSG Hamburg ist in einem sehr ähnlichen Fall dem Gutachten mit 46,25 Punkten gefolgt: Antriebslosigkeit (F 4.3.11) ist eine „sehr schwere Form der Antriebsstörung“ mit aufwendiger Motivierung durch andere; eine aktive Lebensführung spricht dagegen (L 1 P 4/23 D, Rn. 53–54, 94). Fällt ein Kriterium eine Stufe niedriger aus, sinkt Modul 3 von 15 auf 11,25 gewichtete Punkte, und die Schwelle wird knapp verfehlt (Rn. 68).

**Belege:**

- [[urteil-lsg-hh-2023-12-07-l-1-p-4-23-d]] – LSG Hamburg, Urteil vom 07.12.2023, L 1 P 4/23 D, Rn. 53 (Definition Antriebslosigkeit), Rn. 54 und 94 (Aktivität widerlegt Antriebslosigkeit), Rn. 68 (Rechenweg: 46,25 statt 50 Punkte), Rn. 73 (objektive Beweislast). Ergebnis: kein Erfolg.
- Ergänzend zum Schwellen-Effekt in Modul 3: [[urteil-lsg-mv-2024-09-05-l-6-p-5-21]], Rn. 42–43 (ein Einzelpunkt weniger: Modul 3 fällt von 15 auf höchstens 7,5 gewichtete Punkte).
- Grundlagen: [[schwellenwert-effekt]], [[pflegegrade-und-schwellenwerte]], [[berechnung-des-pflegegrads]].

**Woran ein normaler Chat typischerweise scheitert:** Er rechnet die gewichteten Punkte in Modul 3 eventuell falsch, weil er die Stufen der Einzelpunkte nicht kennt. Er verwechselt Antriebslosigkeit (4.3.11) leicht mit Ängsten (4.3.10) oder mit dem Impulsgeben bei Demenz. Ein passendes Urteil nennt er ohne Quelle meist nicht nachprüfbar.

## Selbst ausprobieren

Diese Fragen haben hier keine Lösung. Stellen Sie sie beiden Varianten und bewerten Sie mit dem Raster. Prüfen Sie jede genannte Fundstelle selbst im [[urteile-katalog]] oder auf der Einzelseite.

1. „Ein Kind mit Diabetes wehrt sich nachts gegen das Blutzuckermessen. Gibt es dafür Punkte in Modul 3, auch wenn keine psychische Erkrankung vorliegt?“
2. „Mein Klient hat den Hausbesuch des Medizinischen Dienstes verweigert. Darf die Kasse ihm deshalb den bisherigen Pflegegrad entziehen?“
3. „Bringt es etwas, im Widerspruch ein Privatgutachten mit viel höheren Punkten vorzulegen?“

> [!tip] Für die Auswertung in der Gruppe
> Fragen Sie nach jeder Antwort: Welche Aussage könnte ich morgen im Widerspruch zitieren? Welche müsste ich erst prüfen? Das ist der eigentliche Unterschied zwischen beiden Varianten.

## Für die Beratung

- **Keine Fundstelle ohne Prüfung übernehmen.** Das gilt für beide Varianten. Auch das Wiki verweist auf Einzelseiten, damit man die Randnummer im Urteilstext nachlesen kann.
- **Auf das Datum achten.** Mehrere Fragen hängen an Entscheidungen von 2024 bis 2026 und an der BRi 2026. Ältere Urteile können überholt sein (Frage 2).
- **Instanz beachten.** Ein BSG-Urteil wiegt mehr als ein Urteil eines Sozialgerichts (Frage 3).
- **Fehler in Urteilstexten gibt es.** Frage 4 zeigt einen Widerspruch zwischen Urteil und Gesetz. Im Zweifel gilt der Gesetzestext.

## Verwandte Seiten

- [[so-funktioniert-dieses-wiki]], [[glossar]]
- [[urteile-uebersicht]], [[urteile-katalog]], [[quelle-urteile]]
- [[urteile-pflegegrad-und-module]], [[urteile-kinder]], [[urteile-rueckstufung-und-aufhebung]], [[urteile-fristen-und-verfahren]], [[urteile-besondere-bedarfskonstellation]], [[urteile-gutachten-und-beweis]]
- [[fall-frau-p-widerspruch]], [[fall-frau-p]], [[widerspruch-schreiben]]

## Quellen

- LSG Mecklenburg-Vorpommern, Urteil vom 05.09.2024, L 6 P 5/21 – [Volltext](../../raw/urteile/255bff7e5250724e.txt)
- LSG Mecklenburg-Vorpommern, Urteil vom 30.07.2026, L 6 P 7/24 – [Volltext](../../raw/urteile/47ee0be215020ae2.txt)
- BSG, Urteil vom 12.12.2024, B 3 P 1/24 R – [Volltext](../../raw/urteile/2a92efcd2b466106.txt)
- BSG, Urteil vom 12.12.2024, B 3 P 7/23 R – [Volltext](../../raw/urteile/c3f4f94c6de0ac0a.txt)
- Bayerisches LSG, Beschluss vom 17.11.2022, L 4 P 35/20 – [Volltext](../../raw/urteile/1b99b959a33d0fdd.txt)
- SG München, Urteil vom 08.04.2025, S 64 P 10/24 – [Volltext](../../raw/urteile/1bb1feff39d4c4e4.txt)
- SG Karlsruhe, Gerichtsbescheid vom 30.08.2019, S 11 P 2393/18 – [Volltext](../../raw/urteile/afa1385f4780ff02.txt)
- BSG, Urteil vom 30.11.2023, B 3 P 5/22 R – [Volltext](../../raw/urteile/ec3508b2c8956249.txt)
- BSG, Urteil vom 22.02.2024, B 3 P 1/22 R – [Volltext](../../raw/urteile/efb9da9c18833149.txt)
- BSG, Urteil vom 05.03.2026, B 3 P 5/24 R – [Volltext](../../raw/urteile/0964bb466c0f3c72.txt)
- LSG Hamburg, Urteil vom 07.12.2023, L 1 P 4/23 D – [Volltext](../../raw/urteile/8665e2ad9e09af07.txt)
- [BRi 2026](../../raw/bri/BRi_pflegebegutachtung_1026.pdf), S. 70 (F 4.3.10), S. 78 (F 4.5.16)
- § 18c Abs. 5 SGB XI – [Gesetzestext](../../raw/sgb_xi/sgb_xi_par_18c.md)
- Widerspruch Frau P. (`raw/dummy_gutachten/`, nicht öffentlich), ausgewertet in [[fall-frau-p-widerspruch]]
