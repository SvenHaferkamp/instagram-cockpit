# Aufbau eines Reels

Fachwissen für Typ, Länge, Skript, Texte im Bild, Loop und CTA. Zahlen mit Nummer stehen in
`../instagram/wissen/instagram-wissen.md` und werden hier nur verwiesen.

## Typ und Länge

Grundlage: W4.7 (7 bis 15 Sekunden für hohe Abschlussquote, 45 bis 60 Sekunden für mehr
Interaktion, 🟡) und W4.8 (durchschnittliche Watch Time 8,5 Sekunden, 🟡). Die Zuordnung der
Typen ist [Schlussfolgerung].

| Typ | Erkennbar an | Ziellänge |
|---|---|---|
| Mythos | korrigiert eine Fehlannahme | 7 bis 15 s |
| Schneller Tipp | ein umsetzbarer Gedanke | 7 bis 15 s |
| Ohne Sprache | Behandlung, Ablauf, Vorher und Nachher, Produkt, nur Texte im Bild | 7 bis 15 s |
| Technik | zeigt, wie etwas richtig gemacht wird | 15 bis 30 s |
| Erklärung | schlüsselt ein Konzept auf | 15 bis 30 s |
| Geschichte | Erlebnis, Kundenfall, Ergebnis | 15 bis 30 s |
| Kleine Anleitung | mehrere Schritte | 45 bis 60 s |

**Standard:** 15 bis 30 Sekunden. Ziel Reichweite und neue Leute: eher kurz. Ziel Tiefe,
Kommentare, Vertrauen bei hohem Kaufrisiko (M2): darf länger sein, wenn jeder Beat trägt.
Kurz ist meist richtig.

**Ein Reel, eine Aussage.** Hat das Skript zwei, sind es zwei Reels. Das sagen und die zweite
als Idee für `themenpool.md` anbieten.

## Abschnitte und Zeiten

| Abschnitt | 7 bis 15 s | 15 bis 30 s | 45 bis 60 s | Aufgabe |
|---|---|---|---|---|
| HOOK | 0 bis 2 s | 0 bis 3 s | 0 bis 3 s | stoppen. Kommt aus dem Skill `hook` |
| PROBLEM | zusammen mit LÖSUNG 2 bis 10 s | 3 bis 8 s | 3 bis 8 s | warum es den Zuschauer betrifft, ein Satz |
| LÖSUNG | | 8 bis 22 s | 8 bis 45 s | eine Sache pro Beat, das Bild wechselt mit jedem Beat |
| PAYOFF | 10 bis 13 s | 22 bis 27 s | 45 bis 55 s | einlösen, was der Hook versprochen hat |
| CTA und LOOP | letzte 2 s | letzte 3 s | letzte 5 s | genau eine Bitte, und das Ende führt zum Anfang |

Der Payoff kommt vor dem CTA. Wer bis zum Ende wartet, um den Hook einzulösen, verliert die
Leute in der Mitte [Schlussfolgerung].

## Skript zum Sprechen

- Ansprache, Wörter und Ton nach `stimme.md`. Ein Satz, den der Sprecher nie sagen würde, kostet
  einen zweiten Dreh.
- Kurze Sätze, höchstens 15 Wörter. So, wie man spricht, nicht wie man schreibt.
- Regie in Klammern: (Pause), (betont), (zeigt auf …), (Schnitt).
- Kein Füll-Einstieg: keine Begrüßung, kein Name, kein „In diesem Video zeige ich dir“, kein
  „Heute geht es um“. Das Reel beginnt mit dem Satz, der sonst in Sekunde sechs käme.
- Zahlen statt Adjektive. „40 Minuten“ schlägt „schnell“. Fehlt die Zahl: `{{…}}`, nie erfinden.
- Teilbar bauen: Wem würde man das schicken? Sends wiegen bei Nicht-Followern stark (W1.2, 🟢).
- Beweise nur aus `stimme.md`, Abschnitt 6, mit Freigabe „darf öffentlich“.

**Form im Beitrag:** eine Zeitmarke pro Beat, drei Spuren.

```
[0:00] HOOK
Gesprochen: „…“
Im Bild: „…“
Visuell: [Einstellung, Geste, Gegenstand]

[0:03] PROBLEM
Gesprochen: „…“
Visuell: […]
```

## Texte im Bild

Ein eigenes Skript, getrennt vom gesprochenen. Es wird gelesen, bevor es gehört wird. Viele
schauen ohne Ton (W5.6).

| Regel | Wert |
|---|---|
| Hook im Bild | ab dem ersten Bild, höchstens 6 Wörter (`../hook/traeger.md`) |
| Weitere Einblendungen | höchstens 6 Wörter je Einblendung, eine Aussage [Schlussfolgerung] |
| Standzeit | so lange, dass man den Text zweimal lesen kann. `beats.py` schätzt 0,6 s pro Wort, mindestens 1,5 s |
| Platz | außerhalb der Safe Zones aus `design.md`, sonst oben etwa 15 %, unten etwa 25 % frei (W4, Maße) |
| Untertitel | für den gesprochenen Teil einbrennen, damit auch ohne Ton alles ankommt [Schlussfolgerung] |
| Schrift und Farbe | aus `design.md`, Abschnitte 2, 3 und 8 |

Liste im Beitrag:

| Zeit | Text im Bild | Platz |
|---|---|---|
| 0:00 bis 0:02 | „…“ | Mitte oben |

## Reels ohne Sprache

Für Behandlung, Ablauf, Vorher und Nachher, Produkt oder wenn laut `stimme.md`, Abschnitt 4
niemand spricht.

- **Erstes Bild:** das Ergebnis oder der stärkste Moment, in Bewegung (Muster 3C oder 3B in
  `../hook/muster.md`). Kein Vorspann.
- **Texte im Bild tragen die Geschichte:** drei bis fünf Einblendungen, z. B. Ausgangslage,
  Schritt, Ergebnis, CTA.
- **Musik:** nur aus der Instagram-App oder mit geklärter Lizenz (W11.5). Musik lässt sich
  nachträglich tauschen (W10).
- **Recht:** Vorher und Nachher bei Heilberufen, Kosmetik und Gesundheit nur nach W11.3 und den
  Leitplanken in `kernkunde.md` [prüfen lassen]. Erkennbare Personen nur mit Einwilligung (W11.2).
- **Skript für `beats.py`:** Einblendungen als `TEXT:`, Bilder ohne Text mit fester Dauer `[2s]`.

## Loop

Das Ende führt zum Anfang zurück, damit der zweite Durchlauf nahtlos beginnt. Wiederholungen
zählen beim Reel-Ranking (W1.4, 🟡).

| Art | So geht es | Beispiel (Fahrradwerkstatt) |
|---|---|---|
| Wort-Loop | Der letzte Satz greift ein Wort oder eine Frage aus dem Hook auf | Hook „Warum quietscht deine Bremse?“, Ende „… und genau deshalb quietscht sie.“ |
| Satz-Loop | Der letzte Satz bricht so ab, dass der erste ihn fortsetzt | Ende „Das Dumme ist nur:“, Anfang „Deine Bremse quietscht erst, wenn es zu spät ist.“ |
| Bild-Loop | Letzte Einstellung gleich der ersten | Rad dreht sich am Anfang und am Ende im selben Ausschnitt |

`beats.py` prüft den Wort-Loop. Ein Bild-Loop steht im Skript als `LOOP: (…)` und wird im
Schnitt geprüft.

## CTA

Genau einer (Basis-Check B8). Quelle in dieser Reihenfolge:

1. Spalte „CTA“ der Zeile im Redaktionsplan
2. Kaufmerkmal M4 des Kernkunden (`../instagram/wissen/kaufmerkmale.md`)
3. Ziel des Beitrags

| Ziel | CTA im Reel |
|---|---|
| Sends, neue Leute (Standard) | „Schick das an jemanden, der …“ (W5, Umsetzung) |
| Saves | „Speicher dir das für …“ |
| Kommentare | eine konkrete Frage, die man in einem Wort beantworten kann |
| Anfrage per DM | „Schreib mir STICHWORT“ oder Comment-to-DM (W8) |
| Termin, Besuch | Link in der Bio oder Ort und Anlass. Nie mehrere Wege auf einmal |

Bei hohem Kaufrisiko (M2) weich: speichern, DM mit Stichwort. Selten direkt verkaufen.

## Herkunft

Aufbau nach Svens bisherigem Reel-Teil. Beat-Sheet, Loop und getrennte Texte im Bild nach Jake
Schincariols `ig-reel` (MIT, siehe `CREDITS.md`), in eigenen Worten neu gefasst.
