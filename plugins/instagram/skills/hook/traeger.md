# Träger: wo der Hook steht und wie lang er sein darf

Der Kernhook ist die Aussage, die den Daumen stoppt. Er bleibt gleich. Jeder Träger formt ihn
für seinen Platz aus. Gestaltungsregeln aus `design.md` (Safe Zones, Schriftgrößen, Wortzahl)
gehen vor.

Längen ohne Nummer aus `../instagram/wissen/instagram-wissen.md` sind Erfahrungswerte und als
[Schlussfolgerung] markiert.

## Welcher Träger zu welchem Format

| Format | Träger, in der Reihenfolge, in der sie gesehen werden |
|---|---|
| Reel | Bild in Sekunde 0, Text im Bild, gesprochener Satz, erste Zeile der Caption |
| Karussell | Titelfolie, Folie 2, erste Zeile der Caption |
| Einzelbild | Text im Bild, erste Zeile der Caption |
| Reel-Cover | Cover-Text |
| Story | erster Frame |
| Caption allein (z. B. für einen fertigen Beitrag) | erste Zeile vor „mehr“ |

Unbekanntes Format: den Träger nehmen, der zuerst gesehen wird, und nachfragen.

## Reel: die ersten 3 Sekunden

Bis zur Hälfte der Zuschauer springt in den ersten 3 Sekunden ab (W5.1). Viele schauen ohne
Ton, deshalb steht der Hook als Text im Bild und wird gesprochen (W5.6).

| Träger | Regel |
|---|---|
| Bild in Sekunde 0 | Bewegung oder Kontrast ab dem ersten Bild: Geste, Gegenstand in der Hand, Ergebnis, Schnitt. Kein stehender Kopf, der erst Luft holt |
| Text im Bild | höchstens 6 Wörter, nie mehr als 8, in unter 2 Sekunden lesbar. Steht ab dem ersten Bild. Trägt den Hook allein, für alle ohne Ton [Schlussfolgerung] |
| Gesprochen | in höchstens 3 Sekunden sagbar. Bei 150 Wörtern pro Minute sind das etwa 7 Wörter. Tempo aus `stimme.md`, Abschnitt 4, sonst 150. Ergänzt den Text im Bild, liest ihn nicht vor |
| Platz | Text im Bild außerhalb der Safe Zones aus `design.md`, sonst oben etwa 15 %, unten etwa 25 % frei (W4, Maße). Nie dort, wo die Caption liegt |

**Gesprochen und Text im Bild sind zwei Sätze.** Beispiel (Tischlerei):
- Text im Bild: „Kein Lack. Nur Öl.“
- Gesprochen: „Diese Platte hat drei Kinder und einen Hund überlebt.“

Reels ohne Sprache (Behandlung, Vorher und Nachher, Produkt): Bild in Sekunde 0 und Text im Bild
tragen alles. Muster 3C oder 3B. Bei Heilberufen und Kosmetik W11.3 beachten.

## Karussell: Titelfolie und Folie 2

| Träger | Regel |
|---|---|
| Titelfolie | höchstens 8 Wörter als Überschrift, eine Aussage, auf dem Handy im Feed ohne Antippen lesbar [Schlussfolgerung]. Eine Unterzeile darf präzisieren, wiederholt den Hook nicht. Gibt `design.md` eine andere Wortzahl vor, gilt sie |
| Folie 2 | zweiter Hook und erstes Einlösen. Instagram zeigt nicht gewischte Karussells teils ab Folie 2 erneut (W10, 🔴). Folie 2 muss also auch allein stoppen |

**Titelfolie nach Inhalt des Karussells:**

| Inhalt | Titelfolie |
|---|---|
| Geschichte, Kundenfall | eine Schleife öffnen: Neugier auf den Ausgang, die Lehre noch nicht verraten |
| Liste, Anleitung, Checkliste, Kundenfrage | das Versprechen nennen: Der Leser will vorher wissen, was er bekommt |
| Mythos, Problem und Lösung | die These oder das Problem direkt aussprechen |

Den Rest der Folien plant der Skill `karussell`.

## Einzelbild und Reel-Cover: Text im Bild

| Träger | Regel |
|---|---|
| Einzelbild | höchstens 8 Wörter, eine Aussage [Schlussfolgerung] |
| Reel-Cover | 3 bis 5 Wörter, im Profilraster lesbar [Schlussfolgerung]. Wichtiges im mittleren Ausschnitt 1080 × 1440, weil das Raster das Cover beschneidet (W4, Maße) |

Das Cover sagt, worum es geht. Es muss nicht der Reel-Hook sein, darf ihn aber kürzen.
Gestaltung, Bildidee und Briefing macht der Skill `bild`.

## Story: erster Frame

Höchstens 5 Wörter [Schlussfolgerung]. Ein Sticker (Umfrage, Frage) darf Teil des Hooks sein.
Abfolge und Sticker plant der Skill `story`.

## Caption: erste Zeile vor „mehr“

Im Feed sind etwa die ersten 125 Zeichen sichtbar, der Rest steht hinter „mehr“ (W5.2).

| Regel | Wert |
|---|---|
| Zeile 1 | allein verständlich. Richtwert 25 bis 50 Zeichen, kürzer schlägt länger [Schlussfolgerung] |
| Zeile 2 | die Wendung: eine Zahl, ein „Aber“, ein ausgeräumter Einwand |
| Suchbegriff | ein Suchbegriff des Kernkunden aus `kernkunde.md` im ersten Satz (W5.5, 🔴 Test) |
| Mit Bild oder Video | ergänzen, nicht wiederholen. Bei Instagram stoppt zuerst das Bild. Die Caption-Zeile ist der zweite Hook für alle, die schon stehen geblieben sind |

Die ganze Caption schreibt der Skill `caption`. Der Hook-Skill liefert nur die erste Zeile.

## Prüfen mit dem Skript

| Träger | Aufruf |
|---|---|
| Gesprochen | `python3 "<Skill-Ordner>/scripts/hookscore.py" hooks.txt --wpm [Tempo]` |
| Text im Bild, Titelfolie, Folie 2, Cover, Story | `python3 "<Skill-Ordner>/scripts/hookscore.py" hooks.txt --traeger bild` |
| Caption-Zeile | `python3 "<Skill-Ordner>/scripts/hookscore.py" hooks.txt --traeger caption` |

Siezt der Account laut `stimme.md`: `--ansprache sie` dazu.
