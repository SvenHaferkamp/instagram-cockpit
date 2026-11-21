# Cover und Raster

## Reel-Cover

Das Cover sieht man an zwei Stellen: im Profilraster als verkleinerten Ausschnitt und im
Reels-Bereich des Profils. Im Raster entscheidet es, ob jemand, der vom Beitrag aufs Profil
kommt, ein zweites Reel ansieht.

**Maße (W4):** Das Cover ist 1080 × 1920. Im Raster sichtbar ist der mittlere Ausschnitt
1080 × 1440, also von y 240 bis y 1680.

**Sicherer Bereich für Text:** von y 288 bis y 1440, seitlich nach `design.md`, Abschnitt 7.
So liegt der Text im Ausschnitt des Rasters und zugleich frei von Bedienelementen, wenn das
Cover im Vollbild erscheint (Safe Zone Story und Reel: oben etwa 15 %, unten etwa 25 %, W4)
[Schlussfolgerung aus beiden Angaben].

**Regeln:**
- Höchstens 6 Wörter, das Thema des Reels, nicht der Witz [Erfahrungswert, 🔴].
- Gleiche Lage, Schrift und Größe des Texts auf allen Covern. So wird das Raster ruhig und
  erkennbar.
- Ein Standbild aus dem Reel, auf dem das Gesicht ruhig und offen ist, nicht mitten im Wort. Oder
  ein eigenes Foto im selben Bildstil.
- Textfeld laut `design.md`, Abschnitt 8, nie im Gesicht.
- **Vorschau-Test:** den Ausschnitt 1080 × 1440 auf etwa 360 px Breite verkleinert ansehen. Ist
  der Text nicht klar lesbar: weniger Wörter, größere Schrift.

**Briefing für das Cover:**

```
## Reel-Cover
- **Text im Bild:** {{höchstens 6 Wörter}}
- **Bild:** Standbild bei {{Sekunde}} oder Foto {{Datei}}
- **Text:** {{Schrift}}, {{px}}, {{Farbe}}, Lage {{z. B. mittig, y 700 bis 1000}}
- **Sicherer Bereich:** y 288 bis 1440, seitlich {{px aus design.md}}
- **Raster:** gleicher Aufbau wie {{Cover der letzten Reels}}
```

Cover lassen sich nach dem Posten ändern (W10). Schwache Cover alter Reels sind deshalb ein
schneller Hebel fürs Profil.

## Raster

Im Blick ist das Profil als Ganzes: Die ersten sechs bis neun Beiträge sind das Schaufenster
(W2, Umsetzung). Profil-Check P7 fragt, ob die ersten neun Cover in Vorschaugröße sagen, worum
es geht.

**Ablauf:**
1. Screenshot der ersten drei bis vier Reihen vom Nutzer. Nie einloggen (G6).
2. Je Kachel ein Wort: **klar** (sagt allein, worum es geht), **unklar** (kein Text, Gesicht
   mitten im Wort, Text zu klein) oder **fremd** (passt nicht zum Rest).
3. Gesamtblick in drei Sätzen: wiederkehrender Aufbau ja oder nein, Wechsel von Gesichtern und
   Flächen, ob die Säulen aus `strategie.md` erkennbar sind.
4. Vorschlag: welche Cover neu sollen, höchstens fünf, die mit dem meisten Gewinn zuerst. Dazu je
   Cover der Text im Bild nach diesem Skill.
5. Hinweise: Drei Beiträge lassen sich oben anpinnen (W2.7), das Raster lässt sich frei sortieren
   (W2.6). Welche drei angepinnt werden, entscheidet der Profil-Check (P4).

**Ergebnis:** Vorschläge im Chat. Neue Cover werden in die Beitragsdatei des jeweiligen Reels
geschrieben, wenn es eine gibt, sonst in eine Datei `JJJJ-MM-TT Raster Cover.md` in
`instagram/beitraege/` mit dem Datum des Tages. Eine Zeile für `profil.md` schreibt nur der
Profil-Check.

## Story-Grafik

Wenn der Skill `story` eine Grafik anfordert, etwa eine Textfolie, eine Ankündigung oder den
Hintergrund für einen Sticker.

- **Maß:** 1080 × 1920 (W4).
- **Text:** höchstens zwei Zeilen, im Bereich von y 288 bis y 1440 (Safe Zone Story, W4).
- **Platz für den Sticker** frei lassen und im Briefing sagen, wo er sitzt. Sticker setzt der
  Nutzer in der App.
- **Bild:** lieber ein Foto mit Gesicht oder Händen als eine Fläche mit Text. Eine reine
  Textfläche nur für die Mitte einer Abfolge.

Ergebnis: ein Briefing-Block im Aufbau oben, zurück an `story`. Keine eigene Datei.
