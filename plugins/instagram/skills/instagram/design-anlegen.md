# Design anlegen

Ergebnis: `instagram/design.md` nach `vorlagen/design.md`. Jeder Skill, der gestaltet oder ein
Briefing schreibt, liest diese Datei. Auch der spätere Video-Skill.

Funktioniert auch ohne Logo und Markenhandbuch.

## Schritt 1: Quellen sammeln

In dieser Reihenfolge, nur ansehen, nie einloggen:

1. **Markenhandbuch oder CI-Unterlagen**, falls vorhanden
2. **Website:** Farben, Schriften und Eckenradien aus dem Seitencode ablesen
3. **Bestehende Instagram-Beiträge**, die dem Nutzer gefallen
4. **Logo-Datei**

Liegen Handbuch und Website vor und widersprechen sich: fragen, was gilt. Die Website zeigt
meist den gelebten Stand, Handbücher veralten.

Eckenradius umrechnen: Radius eines Website-Buttons in px mal etwa 2,8 ergibt den Radius im
1080 breiten Bild. [Faustregel]

## Schritt 2: Lücken schließen

Ohne Quellen oder mit Lücken, **in einer Nachricht**:

1. Wie soll dein Instagram wirken, in drei Wörtern? Und wie auf keinen Fall?
2. Gibt es Farben, die du magst oder die zu dir gehören?
3. Zeig mir ein bis drei Accounts oder Marken, deren Look dir gefällt.

Daraus einen Vorschlag machen: zwei Farben plus Dunkel und Hell, eine Schrift für Überschriften
und eine für Text aus Google Fonts (frei nutzbar), Bildstil in drei Sätzen. Jeden Wert mit
(Vorschlag) markieren.

## Schritt 3: Prüfen

- **Kontrast:** Text zum Hintergrund mindestens 4,5:1. Läuft Python, mit einem kurzen
  Rechenschritt prüfen. Sonst nur Kombinationen vorschlagen, die eindeutig kontrastreich sind
  (dunkler Text auf hellem Grund), und vermerken: „Kontrast ohne Python nicht gemessen.“
- **Schriften:** Lizenz für Social Media klären. Google Fonts sind frei. Gekaufte Schriften:
  Nutzer fragen, ob die Lizenz Social Media abdeckt.
- **Maße und Safe Zones** aus `wissen/instagram-wissen.md`, Abschnitt W4, übernehmen.

## Schritt 4: Speichern und zeigen

1. `design.md` schreiben. Jeder Wert mit Quelle.
2. Dem Nutzer eine Vorschau als Text: Farben mit Hex-Wert, Schriften, ein Beispiel für eine
   Titelfolie in Worten („dunkler Grund, Überschrift in … weiß, 96 px, Akzent als Unterstreichung“).
3. Offene Punkte nennen, z. B. Logo als SVG fehlt.

## Prüfung

| # | Check |
|---|---|
| D1 | Jeder Wert hat eine Quelle oder ist als (Vorschlag) oder (Annahme) markiert |
| D2 | Höchstens zwei Markenfarben plus Dunkel und Hell |
| D3 | Kontrast geprüft oder als ungeprüft markiert |
| D4 | Maße und Safe Zones aus dem Instagram-Wissen, nicht erfunden |
| D5 | Lizenz der Schriften geklärt oder als offener Punkt |
