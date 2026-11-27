# Briefing

Wie aus dem Folienplan ein Gestaltungsbriefing wird, das jemand in Canva, Figma, PowerPoint
oder jedem anderen Werkzeug umsetzen kann. Kein Werkzeug ist Pflicht. Alle Werte zu
Farben, Schriften, Größen und Rändern kommen aus `design.md`. Steht dort nichts: Wert mit
[Annahme] markieren und als offenen Punkt aufnehmen.

## Seitentypen und Wortgrenzen

Jede Folie bekommt genau einen Seitentyp. Die Wortgrenzen sind Richtgrenzen dieses Skills,
damit eine Folie in zwei Sekunden lesbar ist (Erfahrungswert 🔴). Wird es länger: kürzen oder
auf zwei Folien teilen, nie die Schrift kleiner machen.

| Typ | Felder | Grenze | Wo |
|---|---|---|---|
| TITEL | Überschrift, Unterzeile (optional), Bild | Überschrift 8 Wörter, Unterzeile 12 | nur Folie 1 |
| TEXT | Überschrift, Text | Überschrift 8, Text 15 | ab Folie 2 |
| SATZ | Satz | 10 Wörter | ab Folie 2 |
| ZITAT | Zitat, Quelle | Zitat 20 Wörter | ab Folie 2, nur echte Zitate |
| FRAGE | Überschrift (die Frage), Text (die Antwort) | Frage 8, Antwort 15 | ab Folie 2 |
| SCHRITTE | Überschrift, Punkte (nummeriert) | 2 bis 4 Punkte, je 10 Wörter | ab Folie 2 |
| LISTE | Überschrift, Punkte | 2 bis 4 Punkte, je 10 Wörter | ab Folie 2 |
| ZAHL | Zahl, Überschrift, Text | Text 15, Zahl belegt | ab Folie 2 |
| BILD | Bild, Überschrift, Text | Überschrift 5, Text 12 | überall |
| VERGLEICH | Überschrift, A, B | A und B je 10 Wörter | ab Folie 2 |
| ÜBERSICHT | Überschrift, Punkte | bis 5 Punkte, je 8 Wörter | vorletzte Folie |
| CTA | Überschrift, Zeile | Überschrift 8, Zeile 12, genau eine Handlung | nur letzte Folie |

Regeln für alle:
- Eine Aussage pro Folie. Braucht ein Satz ein Komma, um zwei Gedanken zu tragen, sind es
  zwei Folien.
- Höchstens ein Akzent pro Folie: das Wort oder die Wortgruppe, die in der Akzentfarbe oder im
  Akzentschnitt aus `design.md` steht. Im Briefing als „Akzent: …“ angeben.
- Ansprache und Wörter nach `stimme.md`.
- Zahlen nur belegt (G2). Bei ZAHL steht die Quelle im Briefing.

## Für alle Folien

Einmal oben im Briefing, gilt für jede Folie, solange die Folie nichts anderes sagt:

```
Format: 1080 × 1440 (aus design.md, Abschnitt 6)
Safe Zone: {{aus design.md, Abschnitt 7}}
Überschrift: {{Schrift}}, {{px}} · Text: {{Schrift}}, {{px, nie kleiner}} (design.md, Abschnitt 8)
Farben: Grund {{Hex}}, Text {{Hex}}, Akzent {{Hex}}, höchstens drei pro Folie
Foliennummer: {{Punkte · Balken · keine}} (design.md, Abschnitt 8)
Logo und Handle: {{wo, laut design.md}}
```

Fehlt eine Angabe in `design.md`: [Annahme] mit einem vorsichtigen Wert und offenem Punkt. Für
die Schriftgröße gilt dann: Text nicht unter 40 px im 1080 breiten Bild [Annahme, 🔴]. Für die
Safe Zone: 80 px seitlich, 120 px oben, 130 px unten [Annahme, 🔴].

## Je Folie

```
### Folie 3 · TEXT
- **Überschrift:** Belege gehören in einen Ordner, nicht in fünf
- **Text:** Ein Ordner für das ganze Jahr spart dir im Januar den Suchtag.
- **Akzent:** einen Ordner
- **Bild:** keins, heller Grund
- **Gestaltung:** Grund Hell, Überschrift oben links, Text darunter, Standardgrößen
- **Safe Zone:** Standard
- **Alt-Text:** Textfolie: Belege gehören in einen Ordner, nicht in fünf.
```

Felder nach Seitentyp. Das Prüfskript liest die Felder in genau dieser Schreibweise:
`Überschrift`, `Unterzeile`, `Text`, `Satz`, `Zitat`, `Quelle`, `Zahl`, `A`, `B`, `Zeile`,
`Punkte` (darunter eingerückt `1. …`), `Bild`, `Gestaltung`, `Safe Zone`, `Alt-Text`.

Darüber im Abschnitt „Inhalt“ eine Tabelle zum schnellen Lesen:

| Folie | Typ | Text | Bild |
|---|---|---|---|
| 1 | TITEL | Vier Belege, die im Januar fehlen | Foto am Schreibtisch |

## Bild je Folie

- **Eigenes Foto vor allem anderen.** Gesichter und Hände halten den Blick. Aus
  `instagram/material/` oder vom Nutzer. Fehlt eins: beschreiben, was zu fotografieren ist
  (Motiv, Ausschnitt, Licht), und „Foto fehlt“ in den Abschnitt Material.
- **Bild groß oder gar nicht.** Ein kleines Foto in der Ecke trägt nichts. Auf einer BILD-Folie
  nimmt das Foto etwa die halbe Folie oder mehr ein [Erfahrungswert, 🔴].
- **Text nie im Gesicht.** Textfeld laut `design.md`, Abschnitt 8.
- **Dasselbe Foto nicht in zwei Karussells direkt hintereinander.**
- **Grafik statt Foto**, wenn Zahlen oder Abläufe es verlangen: flach, im Bildstil aus
  `design.md`, Abschnitt 5.
- **KI-Bilder** nur, wenn `design.md` sie erlaubt, gekennzeichnet (W11.4). Nie für Personen,
  Ergebnisse oder Vorher und Nachher. Einen Bildprompt schreibt auf Wunsch der Skill `bild`.

## Alt-Text

Für Folie 1 und jede Folie mit Foto, besser für jede Folie. Beim Hochladen pro Bild unter
„Erweiterte Einstellungen“ eintragen [Unverifiziert, Menüname je nach App-Version].

- Ein bis zwei Sätze: was man sieht, dann der Text auf der Folie.
- Der Suchbegriff des Kernkunden darf natürlich vorkommen, weil Alt-Texte bei Google erscheinen
  (W2.5). Nie Stichwörter stapeln.

## Beschnitt im Profilraster

Im Profilraster erscheint nur die Titelfolie, verkleinert auf etwa ein Drittel der
Bildschirmbreite.

- **Bei 1080 × 1440 (3:4)** zeigt das Raster die ganze Titelfolie (W4, Maße).
- **Bei 1080 × 1350 (4:5)** schneidet das Raster links und rechts je etwa 30 bis 35 px ab
  [Schlussfolgerung aus dem Seitenverhältnis]. Text der Titelfolie dann deutlich innerhalb der
  Safe Zone halten.
- Das Raster-Format hat sich schon mehrmals geändert. Wichtiges deshalb in die Mitte, nicht an
  den Rand.
- **Vorschaugröße testen:** Titelfolie auf etwa 360 px Breite verkleinert ansehen. Ist die
  Überschrift dann nicht lesbar: weniger Wörter, nicht kleinere Schrift.

Im Briefing der Titelfolie steht deshalb immer: „Text im Rasterbereich, mittig, lesbar bei
360 px Breite.“

## Prinzipien für die Umsetzung

Gelten in jedem Werkzeug.

- **Erst Texte freigeben, dann gestalten.** Änderungen im Werkzeug kosten mehr Zeit als in der
  Datei.
- **Vorlage kopieren, nie überschreiben.** Pro Karussell eine Kopie der Vorlage aus
  `design.md`, Abschnitt 6.
- **Originale bleiben unverändert.** Fotos als Kopie bearbeiten (`ablage.md`, Bilder und Videos).
- **Gleiche Ränder, Schriften und Akzentfarbe auf jeder Folie.** So liest es sich als ein Satz
  Folien.
- **Übergang über die Naht (optional):** Ein Element, das von Folie 1 nach Folie 2 hinüberläuft,
  zeigt, dass es weitergeht. Text liegt nie auf der Naht. Folienreihenfolge danach nicht mehr
  ändern.
- **Export:** JPEG oder PNG, Dateinamen `01`, `02`, `03` …, damit die Reihenfolge beim Hochladen
  stimmt. Ablage dort, wo der Nutzer es sagt, Standard `instagram/material/`.
- **Am Handy ansehen**, bevor hochgeladen wird.
