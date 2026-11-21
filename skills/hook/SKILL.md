---
name: hook
description: >
  Schreibt 3 Hook-Varianten für jedes Instagram-Format: Reel (gesprochen und Text im Bild in
  den ersten 3 Sekunden), Karussell (Titelfolie und Folie 2), Einzelbild und Reel-Cover (Text
  im Bild) und die erste Caption-Zeile vor „mehr“. Wählt die Muster nach Kernkunde,
  Kaufmerkmalen, Ziel und Stimme, prüft jede Variante mit Ja/Nein-Checks und einem Score,
  empfiehlt eine plus eine für den Test und markiert Unbelegtes als {{…}}. Zieht auf Wunsch
  den Hook aus einem fremden Post heraus und macht daraus eine leere Schablone.
  Trigger: "Hook", "Hooks", "Hook schreiben", "Hook-Varianten", "Einstieg fürs Reel",
  "erste 3 Sekunden", "welcher Hook steckt da drin",
  "Hook aus diesem Post", "zerleg den Hook", "/hook".
  Ganze Beiträge schreiben reel, karussell, story, bild und caption, die diesen Skill für
  ihren Hook aufrufen. Nicht für LinkedIn.
argument-hint: "[Thema oder Kernaussage | ID aus dem Redaktionsplan | zerlegen + Post]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Hook

Ein Hook ist die Aussage, die den Daumen stoppt. Er hängt nicht am Format. Das Format bestimmt
nur, wo er steht und wie lang er sein darf (`traeger.md`).

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es: auf
   den Skill `instagram` (Einrichtung) verweisen. Ohne Einrichtung nur auf ausdrücklichen Wunsch
   arbeiten, jede Annahme zum Kunden mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `kernkunde.md`: Kernkunden mit Problem in ihren Worten, Einwänden, Suchbegriffen,
     Kaufmerkmalen, Leitplanken
   - `stimme.md`: Ansprache, Wörter, die passen und nie passen, Haltung (Abschnitt 5), Beweise
     (Abschnitt 6), Hooks (Abschnitt 7: passt, passt nicht, eigene Hooks mit Faktor),
     Sprechtempo (Abschnitt 4)
   - `strategie.md`: Säulen und ihr Zweck, falls die Zeile keine Säule nennt
   - `redaktionsplan.md`: die Zeile, wenn eine ID genannt ist
   - `design.md`: nur bei Text im Bild (Safe Zones, Wortzahl)

Fachwissen: `../instagram/wissen/instagram-wissen.md`, Abschnitte W5 (Hooks und Captions) und W1
(Ranking), nur diese laden. Ableitung aus den Kernkunden: `../instagram/wissen/kaufmerkmale.md`.

## Modus

| Lage | Modus |
|---|---|
| Thema, Idee, ID oder Aufruf durch einen anderen Skill | **Schreiben**, dieser Ablauf |
| Fremder Post, Screenshot, „welcher Hook steckt da drin“, „zerleg den Hook“ | **Zerlegen**, `zerlegen.md` |

## Schreiben

### Schritt 1: Kontext

Gebraucht wird, einmal gesammelt gefragt, wenn etwas fehlt:

1. **Kernaussage:** ein bis zwei Sätze. Was soll hängen bleiben?
2. **Format:** Reel, Karussell, Einzelbild, Reel-Cover, Story oder nur Caption-Zeile
3. **Material:** Zahlen, Erlebnisse, Zitate, Kundenfragen, die im Beitrag vorkommen
4. **Kernkunde:** welcher aus `kernkunde.md`. Steht in der Zeile im Redaktionsplan
5. **Ziel:** Sends, Saves, Kommentare, Follows oder Anfrage. Aus Säule und CTA der Zeile, sonst
   aus dem Zweck der Säule in `strategie.md`. Nicht extra fragen

Stehen 1 bis 3 im Auftrag: direkt weiter. Bringt der Nutzer ein Skript, Bild oder fertigen
Beitrag mit, Kernaussage und Material selbst daraus ziehen.

### Schritt 2: Die Erkenntnis (intern)

Fünf bis sieben Blickwinkel auf die Kernaussage sammeln: das überraschendste Detail, der Irrtum
dahinter, die Szene, die es zeigt, die Zahl, die es trägt, wer sich genau gemeint fühlt, welcher
Einwand aus `kernkunde.md` dazu passt.

Daraus **die Erkenntnis** in einem Satz: der Denkfehler, der Widerspruch oder die unbequeme
Wahrheit im Thema. Sie widerspricht der naheliegenden Erklärung, verschiebt den Blick zum
Zuschauer selbst oder lässt ihn sich ertappt fühlen. Sie darf sanft sein, wenn `stimme.md` das
verlangt. Alle drei Varianten tragen sie aus verschiedenen Winkeln. Nur auf Nachfrage ausgeben.

### Schritt 3: Muster wählen

Aus `muster.md`, in dieser Reihenfolge der Filter:

1. **`stimme.md`, Abschnitt 7:** „Passt nicht“ fliegt raus. „Passt zu uns“ wird bevorzugt.
2. **Kaufmerkmale** des Kernkunden (Tabelle in `muster.md`).
3. **Ziel** (Tabelle in `muster.md`).
4. **Inhalt:** Welches Muster trägt die Erkenntnis am stärksten?

Regeln:
- Drei Varianten aus mindestens zwei verschiedenen Hauptmustern (1 bis 5).
- Hat `stimme.md` eigene Hooks mit Faktor ab 3: Eine Variante übernimmt deren Skelett.
- Löst ein Filter einen anderen auf (z. B. Ziel Sends spricht für 1B, `stimme.md` sperrt 1B),
  das in der Ausgabe unter „Wahl“ in einem Satz sagen.

### Schritt 4: Varianten schreiben

Genau drei. Jede besteht aus:

1. **Kernhook:** die Aussage in einem Satz, unabhängig vom Format
2. **Träger:** die Ausformung für jeden Träger des Formats laut `traeger.md`
3. **Payoff:** der erste Satz, die erste Einstellung oder Folie 2. Löst ein, was der Hook verspricht

**Konkret machen.** Klingt eine Variante allgemein („3 Tipps für bessere Abläufe“), in fünf
Stufen aufbauen und danach auf die Länge des Trägers kürzen:

1. einfacher Satz: „Ich habe unsere Terminvergabe umgebaut.“
2. plus Zeitraum: „… in drei Wochen …“
3. plus Zahl: „… von 14 auf 3 Telefonate am Tag …“
4. plus Ergebnis, das der Kernkunde will: „… und niemand wartet mehr in der Leitung.“
5. plus Neugier: „Eine Frage am Telefon hat den Unterschied gemacht.“

Was nicht auf den Träger passt, wandert in den Payoff oder die Caption. Genaue Zahlen schlagen
runde, wenn die genaue stimmt. Jede Zahl kommt aus dem Material.

**Platzhalter statt Erfindung** (Grundregel G2). Braucht eine starke Variante etwas, das nicht
belegt ist, wird sie trotzdem geschrieben, die Lücke steht im Text: `{{Anzahl Mandanten im März}}`,
`{{wörtliche Kundenfrage}}`. Eine starke Variante mit Lücke ist mehr wert als eine schwache ohne.

Ansprache, Wörter und Ton nach `stimme.md`. Leitplanken aus `kernkunde.md` (Branchenrecht,
Tabus) gelten im Hook genauso. Auf Wunsch („gib mir mehr“) bis zu zehn Varianten, dann nur
Kernhook und Payoff, Träger erst für die ausgewählten.

### Schritt 5: Prüfen

**Erst das Skript.** Pro Träger eine Textdatei, eine Zeile pro Variante, außerhalb von
`instagram/` (z. B. im temporären Ordner). Aufrufe in `traeger.md`, Abschnitt „Prüfen mit dem
Skript“. Tempo aus `stimme.md`, Abschnitt 4. Schwächstes Kriterium nachbessern, neu prüfen.
Hooks unter 50 sind noch keine. Kopfkino (2A) und Zeigen (3C) schneiden bei EINSATZ oft
schwach ab, obwohl sie tragen: dort zählt Check H3.

**Dann die Checks.** Jede Variante muss alle bestehen, sonst überarbeiten. Scheitert ein Check
nur an einem Platzhalter, bleibt die Variante drin. Die Checks selbst nicht ausgeben, nur das
Ergebnis.

| # | Check |
|---|---|
| H1 | **Konkret:** Zahl, Zeit, Ort, Szene, Zitat oder Gegenstand im Bild |
| H2 | **Kernkunde erkennt sich:** Der Kernkunde aus `kernkunde.md` denkt „das bin ich“ oder „das betrifft mich“. Es ist klar, welcher |
| H3 | **Offene Schleife:** Man will wissen, wie es weitergeht |
| H4 | **Payoff gedeckt:** Der Beitrag liefert, was der Hook verspricht |
| H5 | **Allein verständlich:** Funktioniert ohne den Rest des Beitrags |
| H6 | **Trägergrenzen:** Sekunden, Wörter und Zeichen laut `traeger.md`, Text im Bild in den Safe Zones |
| H7 | **Passt zu Stimme und Kunde:** kein Muster aus „Passt nicht“, Ansprache stimmt, Muster passt zu den Kaufmerkmalen |
| H8 | **Nicht austauschbar:** nutzt etwas, das nur dieser Account sagen kann (Erfahrung, Haltung, eigener Begriff, eigene Szene). Könnte ein Mitbewerber ihn unverändert posten, fällt er durch |
| H9 | **Keine typischen Fehler:** keine Begrüßung, kein „Stopp, scroll nicht weiter“, keine Vorrede, keine vage Frage, kein abstrakter Kontrast, kein Superlativ ohne Beleg (`muster.md`, „Vorsicht“) |

Dazu die Basis-Checks B1 bis B7 aus `grundregeln.md`. B8 und B9 gelten erst für den ganzen
Beitrag.

**Status je Variante** nach `grundregeln.md`: bereit, überarbeiten oder blockiert (offener
Platzhalter, Leitplanke).

**Ohne Python:** dieselben fünf Kriterien von Hand prüfen (Länge, Konkretes, Einsatz, starkes
Wort vorn, Ansprache) und schreiben: „Ohne Python geprüft, Längen und Zeiten sind geschätzt.“

### Schritt 6: Empfehlen

**Eine Variante zum Posten plus eine für den Test.** Empfehlung ist die, die H1 bis H9 am
klarsten besteht und das Ziel am besten trifft, nicht automatisch die mit dem höchsten Score.
Der Score erkennt schwache Hooks, er sagt nicht voraus, welcher gewinnt.

Wie getestet wird [Schlussfolgerung]:
- **Reel:** die Testvariante als zweiten Take drehen. Danach als Trial Reel nur an Nicht-Follower,
  nach 72 Stunden vergleichen (W10).
- **Karussell, Bild, Cover:** Instagram hat keinen A/B-Test für Beiträge. Die Testvariante beim
  nächsten Beitrag derselben Säule nutzen, oder ein schwaches Cover nachträglich tauschen (W10).

### Schritt 7: Text prüfen lassen und ausgeben

Alle Varianten laufen durch den Skill `klartext` (Grundregeln, „Text vor der Ausgabe“). Ist er
nicht installiert: Basis-Checks trotzdem anwenden, `[ohne klartext]` vermerken.

```
## Hooks für: [Kernaussage in Kurzform]
**Format:** [Format] · **Kernkunde:** [Name aus kernkunde.md] · **Ziel:** [Ziel]
**Wahl:** [ein Satz, wie Stimme, Kaufmerkmale und Ziel die Muster bestimmt haben]

### Variante A: [Kürzel Name] (+ [Kürzel Name]) · [bereit / überarbeiten / blockiert] · Score [Zahl]
**Kernhook:** [ein Satz]
**[Träger 1]:** [Ausformung]
**[Träger 2]:** [Ausformung]
**Payoff:** [erster Satz, erste Einstellung oder Folie 2]
**Warum:** [ein bis zwei Sätze zur Mechanik]

### Variante B: …
### Variante C: …

### Empfehlung
**Posten:** Variante [X], weil [ein Satz].
**Testen:** Variante [Y], weil [ein Satz]. So: [Trial Reel / nächster Beitrag der Säule / Cover tauschen]

### Offene Fragen
1. **Variante [X]:** [Frage, die der Nutzer direkt beantworten kann. Was passiert ohne Antwort?]

Prüfung: [bereit / überarbeiten / blockiert]
Nein bei: [Check-Nummern mit einem Satz]
Offen: [Platzhalter]
```

„Offene Fragen“ weglassen, wenn nichts offen ist. Belastbarkeit aus `instagram-wissen.md` (🟢 🟡 🔴)
mitnennen, wo eine Wissenszeile die Wahl begründet. Ist eine genutzte Zeile älter als sechs
Monate, darauf hinweisen (Kopf von `instagram-wissen.md`).

### Schritt 8: Festhalten

- **Aufruf durch einen anderen Skill:** Nach der Wahl des Nutzers an den aufrufenden Skill
  zurückgeben: Kernhook, alle Träger, Payoff, Kürzel des Musters, Status, offene Platzhalter. Der
  übernimmt sie unverändert und speichert.
- **Eigener Aufruf mit ID:** Gibt es die Datei in `beitraege/` schon, den gewählten Hook in den
  Abschnitt „Hook“ schreiben, mit Kürzel des Musters und einem Satz Begründung. Gibt es sie noch
  nicht: an den Skill des Formats übergeben (`reel`, `karussell`, `bild`, `story`).
- **Ohne ID:** Hooks nur im Chat. Anbieten, die Idee in `themenpool.md` aufzunehmen.

## Aufruf durch einen anderen Skill

`reel`, `karussell`, `bild`, `story` und `caption` rufen diesen Skill für ihren Hook auf. Sie
übergeben Kernaussage, Format, Material, Kernkunde, Ziel und die schon gelesenen Nutzerdateien.
Dann ohne Rückfragen weiter, solange Kernaussage und Format da sind. Ausgabe wie in Schritt 7.

## Lernen aus den Zahlen

Die echte Bewertung kommt aus `auswertung.md`. Hat ein Beitrag einen Ausreißer-Faktor ab 3 (W9),
seinen Hook für die Tabelle in `stimme.md`, Abschnitt 7 vorschlagen: Datum, Format, Hook, Faktor,
Kürzel des Musters. Zeigt sich ein Muster mehrfach stark oder schwach, vorschlagen, es unter
„Passt zu uns“ oder „Passt nicht“ einzutragen. `stimme.md` nur nach Zustimmung ändern
(Grundregel G7).

## Grenzen

- Schreibt Hooks, keine ganzen Beiträge. Skript, Folien, Story-Abfolge und Caption machen die
  Skills der Formate.
- Postet nichts (Grundregel G1). Fremde Hooks nur als Skelett, nie im Wortlaut (G5).
- Erfindet keine Zahlen, Kundenfälle oder Zitate (G2).
