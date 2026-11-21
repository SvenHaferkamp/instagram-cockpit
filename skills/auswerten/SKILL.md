---
name: auswerten
description: >
  Wertet die eigenen Instagram-Beiträge aus: holt die Zahlen (Screenshots der Insights, Export aus
  Metricool, Apify oder abgetippt), trägt sie in auswertung.md ein, rechnet Median und
  Ausreißer-Faktor, vergleicht Gewinner und Verlierer nach Format, Säule, Kernkunde,
  Hook-Muster und Länge und liest dazu den Text der Beiträge. Macht daraus Ideen für den
  Themenpool, schlägt eine Zeile fürs Lernprotokoll der Strategie und funktionierende Hooks für
  stimme.md vor. Erinnert alle drei Monate an den Profil-Check.
  Trigger: "auswerten", "Auswertung", "meine Zahlen", "Insights", "wie liefen meine Beiträge",
  "was hat funktioniert", "warum lief der Beitrag schlecht", "Monatsauswertung", "/auswerten".
  Nicht für fremde Accounts (Skill beobachten) und nicht für die Bewertung des Profils
  (Profil-Check im Skill instagram).
argument-hint: "[Zeitraum | Beitrags-ID]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Auswerten

Jede Regel über Instagram ist eine Vermutung, bis die eigenen Zahlen sie bestätigen. Dieser
Skill findet heraus, was bei diesem Account ungewöhnlich gut oder schlecht lief, und warum. Er
misst jeden Beitrag am Median des eigenen Accounts, nicht an fremden Durchschnittswerten.

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer, besonders G3.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es: auf
   den Skill `instagram` (Einrichtung) verweisen. Ohne Einrichtung nur auf ausdrücklichen Wunsch
   arbeiten und jede Annahme mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `auswertung.md`: Welche Beiträge stehen schon drin? Fehlt sie: aus
     `../instagram/vorlagen/auswertung.md` anlegen.
   - `redaktionsplan.md`: veröffentlichte Beiträge mit ID, Datum, Format, Säule, Kernkunde, Datei
   - `strategie.md`: Kurzfassung (wichtigste Kennzahl), Ziele, Säulen, Lernprotokoll, nächster Check
   - `kernkunde.md`: Kernkunden mit Kaufmerkmal M4
   - `stimme.md`: Abschnitt 7 (Hooks)
   - `profil.md`: Datum der letzten Prüfung
   - die Dateien in `beitraege/` erst in Schritt 5, nur für Gewinner und Verlierer

Fachwissen dieses Skills: `vergleich.md`, abschnittsweise. Datenquellen und Apify:
`../beobachten/apify.md`. Gemeinsames Wissen aus `../instagram/wissen/instagram-wissen.md`, vor
allem W1.7, W5, W8 und W9. Nie abschreiben, immer mit Nummer verweisen.

## Schritt 1: Welche Beiträge

- Alle Beiträge mit Status „veröffentlicht“ im Redaktionsplan, die mindestens drei Tage alt sind
  (W1.7) und noch keine Zeile in `auswertung.md` haben.
- Für den Median zusätzlich die vorhandenen Zeilen der letzten 90 Tage (`vergleich.md`,
  Abschnitt 2).
- Nennt der Nutzer einen einzelnen Beitrag: nur ihn eintragen, aber am Median des Zeitraums
  messen.
- Beiträge, die nicht im Redaktionsplan stehen: mit Datum und Format aufnehmen, ID in der Form
  `JJMM-NN` nach `ablage.md` ergänzen und den Nutzer kurz bestätigen lassen.

## Schritt 2: Zahlen holen

Zahlen nie schätzen (G3). Jede Zahl mit Quelle und Abrufdatum. Wege, beste zuerst:

| Weg | Liefert | Hinweis |
|---|---|---|
| Insights-Screenshots, pro Beitrag „Insights ansehen“ | alles: Reichweite, Sends, Saves, Kommentare, Profilbesuche, Watch Time | der beste Weg. Was unlesbar ist, bleibt leer |
| Export aus Metricool oder einem ähnlichen Werkzeug (CSV) | meist Reichweite, Saves, Shares, Kommentare | Spaltennamen beim Übertragen zuordnen |
| Apify (`../beobachten/apify.md`) | nur Aufrufe, Likes, Kommentare | Notlösung: keine Reichweite, keine Sends, keine Saves |
| Abtippen durch den Nutzer | was er eingibt | in der Quelle „Nutzer“ vermerken |

**Fehlt die Reichweite** (z. B. nur Apify): Spalte Reichweite leer lassen, den Faktor auf die
Aufrufe rechnen und in der Quelle vermerken: „Apify 21.11.2026, Faktor auf Aufrufe“. Aufrufe nie
in die Spalte Reichweite schreiben.

**Anfragen:** nur, was der Nutzer weiß. Einmal pro Lauf fragen: „Kamen über einen dieser Beiträge
Anfragen, Buchungen oder DMs mit Stichwort?“ Unbekannt bleibt leer.

## Schritt 3: Eintragen

Je Beitrag eine Zeile in `auswertung.md`. Die Spalten stehen in `ablage.md` fest: nichts
umbenennen, nichts umsortieren.

- **Format, Säule:** aus dem Redaktionsplan
- **Hook-Muster:** aus dem Abschnitt „Hook“ der Beitragsdatei, eingeordnet nach den Kürzeln in
  `../hook/muster.md`. Ist `hook` nicht installiert: Muster in drei Wörtern, `[ohne hook]`
- **Faktor:** kommt aus Schritt 4
- **Erkenntnis:** erst in Schritt 6, ein kurzer Satz, nur bei Gewinnern und Verlierern

Vor dem Ändern bestehender Zeilen sagen, was sich ändert (G7).

## Schritt 4: Rechnen

```bash
python3 -I "<Skill-Ordner>/scripts/faktor.py" "instagram/auswertung.md" --seit <Datum vor 90 Tagen> --pro Sends --pro Saves --pro Profilbesuche
```

`<Skill-Ordner>` ist der Pfad, den Claude Code beim Laden dieses Skills nennt. Das Skript liest
die Tabelle, lässt Beiträge unter drei Tagen weg, rechnet Median und Faktor und zeigt Sends,
Saves und Profilbesuche je 1.000 Reichweite. Fehlt die Reichweite: `--spalte Aufrufe` auf die
Apify-CSV. Den Faktor mit einer Nachkommastelle in die Spalte Faktor eintragen.

Ohne Python: Median von Hand (mittlerer Wert der sortierten Reichweiten), Faktor je Beitrag,
dazuschreiben: „Ohne Python gerechnet, bitte stichprobenartig nachprüfen.“

## Schritt 5: Vergleichen

Nach `vergleich.md`, Abschnitte 1, 3 und 4:

1. Die wichtigste Kennzahl bestimmen (Strategie, sonst Kaufmerkmal M4).
2. Gewinner (ab 3-fach) und die drei schwächsten nebeneinanderlegen. Zusätzlich die besten nach
   der wichtigsten Kennzahl, falls es andere sind.
3. Den Text der Beiträge aus `beitraege/` dazulesen.
4. Unterschiede nach Hook-Muster, Format, Säule, Kernkunde, Länge, Thema und CTA. Tag und
   Uhrzeit zuletzt.
5. Das Bild in den Zahlen deuten (`vergleich.md`, Abschnitt 4). Reichweite ohne Anfragen und
   keine Reichweite getrennt behandeln.

Ein Muster erst ab zwei Beiträgen. Weniger als 10 Beiträge im Zeitraum: alles als Tendenz.

## Schritt 6: Erkenntnisse und Vorschläge

Höchstens drei Erkenntnisse, je **Erkenntnis · Beleg · Änderung** (`vergleich.md`, Abschnitt 5).

1. **Themenpool:** je Erkenntnis eine oder mehrere Ideen in `themenpool.md`, feste Spalten laut
   `ablage.md`. Quelle „auswerten“. Beleg mit Faktor und ID, z. B. „4,6-fach bei 2610-03,
   3,3-fach bei 2610-05“. Status „offen“.
2. **Lernprotokoll:** eine Zeile für `strategie.md`, Abschnitt 8, als Vorschlag zeigen. Erst
   nach Bestätigung eintragen. Widerspricht die Erkenntnis einer Entscheidung der Strategie
   (Säule, Rhythmus, Format-Mix): als Warnung nennen und auf den Quartals-Check im Skill
   `instagram` verweisen. Die Strategie selbst ändert dieser Skill nicht.
3. **Hooks:** Beiträge ab 3-fach als Zeile für `stimme.md`, Abschnitt 7 vorschlagen (Datum,
   Format, Hook, Faktor). Taucht ein Muster mindestens zweimal bei Gewinnern auf: auch für
   „Passt zu uns“ vorschlagen. Taucht eines mindestens zweimal bei Verlierern auf: für
   „Passt nicht“. Erst nach Bestätigung eintragen.
4. **Beitragsdateien:** im Abschnitt „Nach dem Posten“ Link und Verweis auf die Zeile in
   `auswertung.md` ergänzen.
5. **Lauf festhalten:** unter „Läufe“ in `auswertung.md` nach der Vorlage: Median mit Quelle,
   Ausreißer nach oben und unten, was die Gewinner gemeinsam haben, Nummern im Themenpool,
   Vorschlag für die Strategie.

Jeder Text, der in eine Nutzerdatei geht, läuft vorher durch `klartext`.

## Schritt 7: Erinnerungen

- **Profil-Check:** Ist die neueste Prüfung in `profil.md` älter als drei Monate oder fehlt sie:
  in einem Satz daran erinnern. Ebenso, wenn die Zahlen auf ein Profilproblem zeigen (viele
  Profilbesuche, kaum Anfragen, `vergleich.md` Abschnitt 4).
- **Strategie:** Ist „Nächster Check“ in `strategie.md` erreicht: auf den Quartals-Check im Skill
  `instagram` hinweisen.
- **Themenpool:** Bringt der Lauf keine neue Idee und ist der Pool knapp: Skill `beobachten`
  vorschlagen.

Nur einen nächsten Schritt empfehlen (G10). Die übrigen Erinnerungen als je eine Zeile.

## Schritt 8: Kurzbericht im Chat

Höchstens zwölf Zeilen:

```
AUSWERTUNG  ·  [Zeitraum]  ·  [Anzahl] Beiträge  ·  Median Reichweite [Zahl] ([Quelle])
Wichtigste Kennzahl: [Name], Median [Wert je 1.000 Reichweite]

Gewinner: [IDs mit Faktor]
Schwächste: [IDs mit Faktor]
Erkenntnisse: [1 bis 3, je ein Satz mit Beleg]
Neu im Themenpool: [Nummern]
Zur Bestätigung: Lernprotokoll [ja/nein] · Hooks für stimme.md [Anzahl]
Erinnerung: [Profil-Check / Strategie-Check, falls fällig]
Nächster Schritt: [genau einer]
```

## Grenzen

- Postet, löscht und ändert nichts auf Instagram (G1). Rettungsideen für schwache Beiträge
  (Cover oder Musik tauschen, W10) nur vorschlagen.
- Ändert die Strategie nicht selbst, schreibt nur nach Bestätigung ins Lernprotokoll.
- Bewertet keine fremden Accounts, das macht `beobachten`.

## Prüfung

Vor der Lieferung die passenden Basis-Checks aus `grundregeln.md` (B1, B3, B4, B6) auf jede Idee
und jeden Vorschlag anwenden, dazu:

| # | Check |
|---|---|
| AW1 | Jede Zahl mit Quelle und Abrufdatum, nichts geschätzt, Unbekanntes leer |
| AW2 | Kein Beitrag jünger als drei Tage bewertet |
| AW3 | Faktor auf den Median des eigenen Accounts, Zeitraum genannt |
| AW4 | Bewertet nach Faktor und nach der wichtigsten Kennzahl aus Strategie oder M4 |
| AW5 | Muster erst ab zwei Beiträgen, kleine Stichprobe als Tendenz benannt |
| AW6 | Höchstens drei Erkenntnisse, jede mit Beleg und Änderung |
| AW7 | Spalten in `auswertung.md` unverändert, Aufrufe nie in der Spalte Reichweite |
| AW8 | Nichts im Lernprotokoll und in `stimme.md` ohne Bestätigung |
| AW9 | Themenpool-Zeilen mit Quelle „auswerten“ und Beleg mit Faktor und ID |
| AW10 | Datum des letzten Profil-Checks geprüft, Erinnerung gegeben, falls fällig |

Status und Ausgabeblock wie in `grundregeln.md`:

```
Prüfung: [bereit / überarbeiten / blockiert]
Nein bei: [Check-Nummern mit einem Satz, was zu tun ist]
Offen: [Platzhalter und Fragen]
```
