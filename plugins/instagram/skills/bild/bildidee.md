# Bildidee

Ein gutes Bild zeigt etwas, das gerade passiert. Ein Mensch, der arbeitet, erklärt, zeigt oder
lacht, hält den Blick länger als ein Mensch, der in die Kamera posiert, und viel länger als eine
Fläche mit Text [Erfahrungswert, 🔴].

## Reihenfolge

1. **Eigenes Foto, das schon da ist.** Aus `instagram/material/` oder vom Nutzer.
2. **Eigenes Foto, das noch gemacht wird.** Mit kurzer Anleitung, siehe unten.
3. **Grafik** im Bildstil aus `design.md`, Abschnitt 5: für Zahlen, Zitate, Ankündigungen.
4. **KI-Bild**, nur wenn `design.md` es erlaubt. Siehe unten.

Stockfotos nur, wenn `design.md` sie nicht ausschließt, und nie mit Menschen, die so tun, als
wären sie Kunden oder Team.

## Eine Bildidee beschreiben

Fünf Angaben, jede in einem Satz:

| Angabe | Frage | Beispiel (Physiopraxis) |
|---|---|---|
| Motiv | Wer oder was ist zu sehen? | Die Therapeutin und ein Knie, das Gesicht des Patienten nicht im Bild |
| Was passiert | Welche Handlung, welcher Moment? | Sie zeigt mit zwei Fingern, wo der Schmerz sitzt |
| Perspektive | Von wo wird fotografiert? | Halbnah, auf Augenhöhe der Therapeutin |
| Licht und Ort | Wo, bei welchem Licht? | Behandlungsraum am Fenster, Tageslicht, ruhiger Hintergrund |
| Fläche für Text | Wo bleibt Platz? | Obere Hälfte frei, helle Wand |

**Perspektiven, die fast immer gehen:**
- **Halbnah auf Augenhöhe:** Person bei der Arbeit, wirkt nahbar.
- **Über die Schulter:** zeigt, was die Person sieht oder tut.
- **Draufsicht:** Hände, Werkzeug, Unterlagen auf dem Tisch. Gut, wenn niemand gezeigt werden will.
- **Nah:** ein Detail, das Fachleute erkennen und Laien neugierig macht.

**Für das Hochformat planen:** 3:4 für Einzelbild, 9:16 für Cover und Story (W4, Maße). Das
Motiv steht dann eher in der Mitte, oben oder unten bleibt Fläche für Text.

## Foto machen lassen

Fehlt ein Foto: eine kurze Anleitung für den Nutzer, höchstens fünf Zeilen.

```
Foto: Therapeutin zeigt am Knie, wo es wehtut
Handy hochkant, auf Höhe ihrer Schultern, etwa zwei Meter Abstand
Am Fenster, Tageslicht, Deckenlicht aus
Obere Hälfte bleibt frei für den Text
Drei bis fünf Fotos, leicht anders, das beste nehmen
```

Erkennbare Personen nur mit Einwilligung (W11.2), bei Kunden schriftlich. `kernkunde.md`,
Abschnitt Leitplanken, sagt, wer zustimmen muss.

## Vorhandenes Foto prüfen

- Passt es zur Kernaussage, oder ist es nur gerade da?
- Ist das Gesicht scharf und frei, und bleibt Platz für Text, ohne es zu verdecken?
- Hält es den Bildstil aus `design.md`? Kein starker Filter.
- Wurde es in den letzten Beiträgen schon genutzt?

## KI-Bilder

**Nur wenn `design.md`, Abschnitt 5, „erlaubt mit Kennzeichnung“ sagt.** Steht dort „nicht
erwünscht“ oder nichts: kein KI-Bild vorschlagen, nur auf ausdrücklichen Wunsch und mit
Hinweis, dass `design.md` es anders vorsieht.

Regeln (W11.4):
- Immer kennzeichnen. Beim Hochladen das Label „AI Info“ setzen.
- Nie als echtes Foto ausgeben.
- Nie für Personen, die es gibt, für Kunden, Team, Ergebnisse oder Vorher und Nachher.
- Gut für: Hintergründe, Stimmungen, Gegenstände, Illustrationen.

**Bildprompt auf Wunsch.** Kein Generator ist Pflicht, der Nutzer nimmt den, den er hat. Aufbau:

```
Motiv: {{was zu sehen ist}}
Umgebung: {{Ort, Hintergrund}}
Licht: {{z. B. weiches Tageslicht von links}}
Perspektive: {{z. B. Draufsicht}}
Stil: {{Bildstil aus design.md, Abschnitt 5}}
Farben: {{Haupt- und Akzentfarbe aus design.md, in Worten und als Hex}}
Format: Hochformat {{3:4 oder 9:16}}
Freie Fläche: {{z. B. obere Hälfte ruhig, für Text}}
Ohne: Text, Schrift, Logos, Wasserzeichen, Hände mit falscher Fingerzahl
```

Text kommt nie aus dem Generator, sondern danach im Gestaltungswerkzeug dazu. Generatoren
schreiben Wörter oft falsch [Erfahrungswert]. Auf Wunsch den Prompt auch auf Englisch.

## Alt-Text

Für jedes Einzelbild. Beim Hochladen unter „Erweiterte Einstellungen“ eintragen [Unverifiziert,
Menüname je nach App-Version].

- Ein bis zwei Sätze: was man sieht, dann der Text im Bild.
- Der Suchbegriff des Kernkunden darf natürlich vorkommen, weil Alt-Texte bei Google erscheinen
  (W2.5). Nie Stichwörter stapeln.
- Beispiel: „Physiotherapeutin zeigt am Knie eines Patienten, wo der Schmerz sitzt. Text im
  Bild: Knieschmerz beim Treppensteigen?“
