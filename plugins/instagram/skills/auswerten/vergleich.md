# Auswerten: Fachwissen

Wird von `SKILL.md` abschnittsweise geladen. Gemeinsames Wissen steht in
`../instagram/wissen/instagram-wissen.md` und wird hier nur mit Nummer genannt.

## 1 Die wichtigste Kennzahl

Reichweite zeigt, ob ein Beitrag gesehen wurde. Ob er dem Geschäft genützt hat, zeigt eine
andere Zahl. Deshalb hat jede Auswertung zwei Ranglisten: nach Faktor und nach der wichtigsten
Kennzahl.

**Woher die wichtigste Kennzahl kommt, in dieser Reihenfolge:**
1. `strategie.md`, Kurzfassung „Wichtigste Kennzahl“
2. Kaufmerkmal M4 des Kernkunden, an den sich der Beitrag richtet
   (`../instagram/wissen/kaufmerkmale.md`, Abschnitt M4, Spalte „Wichtigste Kennzahl“)
3. Fehlt beides: Sends pro Reichweite (W9, W8.1) und das als offenen Punkt nennen

Bei mehreren Kernkunden gilt für jeden Beitrag die Kennzahl seines Kernkunden.

**Immer auf Reichweite rechnen,** damit große und kleine Beiträge vergleichbar sind:
Sends, Saves und Profilbesuche je 1.000 Reichweite (`faktor.py --pro Sends`). Engagement auf
Follower und auf Reichweite nie mischen (W9).

**Anfragen und Buchungen** stehen nicht in den Insights. Nur eintragen, was der Nutzer weiß.
Unbekannt bleibt leer, nie geschätzt (G3). Weiß der Nutzer es nie: als offenen Punkt
vorschlagen, Anfragen künftig nach der Quelle zu fragen.

## 2 Zeitraum und Median

- **Median über die letzten 90 Tage**, mindestens über die letzten 10 Beiträge. Hat der Account
  weniger: alle vorhandenen, mit Hinweis, dass der Median wackelt. [Festlegung dieses Skills]
- **Beiträge unter drei Tagen** nicht bewerten (W1.7).
- **Stories** nicht in denselben Median wie Feed-Beiträge. Sie haben eigene Zahlen.
- **Bezahlt beworbene Beiträge** getrennt halten oder weglassen, sonst verzerren sie den Median.

Unter 10 Beiträgen: Ergebnisse als Tendenz formulieren, nicht als Regel. [Faustregel]

## 3 Gewinner und Verlierer vergleichen

**Gewinner:** alle ab 3-fach (W9). Gibt es keinen: die drei stärksten als Tendenz.
**Verlierer:** die drei schwächsten.

Nebeneinanderlegen und nach Unterschieden suchen, in dieser Reihenfolge:

| Merkmal | Woher | Worauf achten |
|---|---|---|
| Hook-Muster | Abschnitt „Hook“ der Datei in `beitraege/`, Muster nach dem Skill `hook` | Unterscheiden sich Gewinner und Verlierer hier, liegt es meist am Anfang (W5.1) |
| Format | Redaktionsplan, Datei | Reel mit Gesicht, Reel ohne Gesicht, Karussell, Bild |
| Säule | Redaktionsplan | Bringt eine Säule Reichweite, eine andere Anfragen? Beides kann richtig sein |
| Kernkunde | Redaktionsplan | Spricht ein Kernkunde deutlich besser an? |
| Länge | Datei: Sekunden, Folienzahl, Zeichen der Caption | Reels grob in Gruppen: unter 15 s, 15 bis 30 s, 30 bis 60 s, über 60 s (W4.7) |
| Thema | Datei, Abschnitt „Kern“ | eigene Geschichte, Kundenfrage, Zahl, Fehler |
| CTA | Datei | Fragt der Beitrag nach dem, was die wichtigste Kennzahl misst? |
| Tag und Uhrzeit | Redaktionsplan | **zuletzt** prüfen und nur nennen, wenn alles andere nichts zeigt. Es ist selten die Ursache |

**Den Text dazulesen:** Für jeden Gewinner und Verlierer die Datei in `beitraege/` öffnen (Spalte
Datei im Redaktionsplan oder `id` im Kopf der Datei). Hook, „Eine Aussage“ und die ersten
125 Zeichen der Caption lesen (W5.2). Fehlt die Datei: aus dem Gedächtnis des Nutzers nur, was er
sicher weiß, sonst „Text unbekannt“.

**Ein Muster braucht mindestens zwei Beiträge.** Ein einzelner Treffer ist ein Hinweis.

## 4 Was die Zahlen sagen

Diese Deutungen sind Erfahrungswerte, keine Regeln von Instagram 🔴. Die eigenen Zahlen über
mehrere Läufe gehen vor.

| Bild in den Zahlen | Wahrscheinliche Ursache | Nächster Schritt |
|---|---|---|
| wenig Reichweite, kaum Nicht-Follower | Hook oder Thema trägt nicht | Skill `hook`, anderes Muster |
| kurze Watch Time, hohe Skip Rate (Reels) | die ersten Sekunden (W5.1) | Skill `hook`, Skill `reel` |
| viel Reichweite, kaum Profilbesuche | Beitrag gefällt, macht aber nicht neugierig auf den Absender | CTA und Bezug zum Angebot prüfen |
| viele Profilbesuche, kaum Follows oder Anfragen | das Profil überzeugt nicht | Profil-Check im Skill `instagram` |
| viele Saves, wenige Sends | wertvoll, aber nicht zum Weiterschicken | „Schick das an …“ testen (W5, Umsetzung) |
| viele Sends, keine Anfragen | erreicht Neue, aber nicht den Kernkunden oder ohne Weg zur Anfrage | Kernkunde und CTA prüfen, W8 |

**Reichweite ohne Anfragen ist kein gescheiterter Beitrag, sondern oft ein Profil- oder
CTA-Problem. Keine Reichweite ist ein Hook-Problem.** Erst das trennen, dann empfehlen.

## 5 Erkenntnisse formulieren

Höchstens drei pro Lauf, je mit Beleg. Form: **Erkenntnis · Beleg · Änderung**.

Gut: „Reels mit einer Szene aus dem Praxisalltag laufen besser · 2610-03 4,6-fach, 2610-05
3,3-fach, beide 2A Szene · ab Dezember jede Woche ein Reel mit Szene“

Schwach: „Reels laufen gut“ (kein Beleg, keine Änderung).

Aus jeder Erkenntnis entsteht:

| Was | Wohin | Wer entscheidet |
|---|---|---|
| eine oder mehrere Ideen (Fortsetzung, gleiches Muster mit anderem Thema, Gegenstück zu einem Verlierer) | `themenpool.md`, Quelle „auswerten“ | Claude trägt ein, Nutzer kann streichen |
| eine Zeile fürs Lernprotokoll | `strategie.md`, Abschnitt 8 | Nutzer bestätigt vorher |
| ein funktionierender Hook | `stimme.md`, Abschnitt 7 | Nutzer bestätigt vorher |
