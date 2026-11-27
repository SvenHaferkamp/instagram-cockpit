# Profil-Check

Das Profil ist kein Schaufenster zum Stöbern. Es ist eine Entscheidungsseite: Jemand kommt von
einem einzigen Beitrag und entscheidet in wenigen Sekunden, ob es hier mehr davon gibt und ob
es für ihn ist.

Ergebnis: neue Prüfung oben in `instagram/profil.md`, Änderungen als fertige Textblöcke.

Läuft nach der Strategie und dann alle drei Monate.

## Schritt 1: Profil holen

Nie einloggen (Grundregel G6). Der Nutzer schickt, in dieser Reihenfolge der Bequemlichkeit:

1. Einen Screenshot vom Kopf des Profils plus die ersten zwei Reihen des Rasters, oder
2. den Link zum öffentlichen Profil, wenn ein Browser oder Apify in der Sitzung verfügbar ist, oder
3. Name-Feld, Bio, Link, Namen der Highlights und angepinnte Beiträge als Text.

Dazu lesen: `kernkunde.md` (Kernkunden, Suchbegriffe, nächster Schritt) und `stimme.md`.

## Schritt 2: Bewerten

Zwölf Teile, zusammen 100 Punkte. Jeder Teil bekommt: **erfüllt** (volle Punkte), **teilweise**
(halbe Punkte) oder **fehlt** (0). Die Gewichte sind Absicht: Name-Feld, erste Bio-Zeile und
angepinnte Beiträge zählen mehr als das Foto, weil ein Fremder genau sie liest, bevor er
entscheidet. Ehrlich bewerten. Die meisten Profile landen beim ersten Mal zwischen 30 und 50.

| # | Teil | Punkte | Erfüllt, wenn | Fehlt typischerweise |
|---|---|---|---|---|
| P1 | Name-Feld | 12 | Name plus Suchbegriff des Kernkunden, höchstens 30 Zeichen (W2.2, W2.3). Bei lokalen Kunden mit Ort | nur der Name |
| P2 | Bio, erste Zeile | 12 | Sagt, für wen und was sich ändert, in den Worten des Kernkunden | Berufsbezeichnung, Aufzählung mit Strichen |
| P3 | Bio, Rest | 8 | Ein Beleg oder ein klares Angebot, als Satz. Alles in 150 Zeichen (W2.4) | Stichwortsalat oder leer |
| P4 | Angepinnte Beiträge | 10 | Drei Beiträge mit drei Aufgaben: bester Beweis, klarste Erklärung des Angebots, beste Vorstellung der Person (W2.7) | nichts angepinnt |
| P5 | Link | 8 | Ein Ziel, das zum nächsten Schritt aus `kernkunde.md` passt | Linkliste mit vielen Optionen, kein Link |
| P6 | Highlights | 8 | 4 bis 6, benannt nach den Fragen eines Käufers (Angebot, Ergebnisse, Ablauf, Über uns), einheitliche Cover | „Sonstiges“, 14 Highlights ohne Ordnung |
| P7 | Raster lesbar | 8 | Die ersten neun Cover sagen in Vorschaugröße, worum es geht | neun Gesichter mitten im Satz, kein Text |
| P8 | Profilbild | 6 | Gesicht füllt den Kreis, aktuell, ruhiger Hintergrund. Bei Firmen: Logo gut lesbar oder Gesicht der Inhaberin | Ganzkörper, dunkel, Logo unlesbar |
| P9 | Handle | 6 | Lesbar, aussprechbar, gleich wie auf anderen Kanälen | Unterstriche und Zahlen |
| P10 | Kategorie und Kontakt | 6 | Business- oder Creator-Konto, passende Kategorie, Kontaktknöpfe funktionieren (W2.8) | privates Konto |
| P11 | Aktivität | 10 | In den letzten sieben Tagen gepostet, Kommentare zum letzten Beitrag beantwortet | Pause von Wochen |
| P12 | Stories | 6 | An den meisten Tagen eine Story | nie |

**Gewicht nach Kaufmerkmalen:** Ist das Kaufrisiko (M2) eines Kernkunden hoch, prüft er das
Profil gründlicher (W3.3). Dann P4, P6 und P7 besonders streng bewerten und im Ergebnis sagen,
dass das Profil hier als Beweis zählt.

Ausgabe:

```
PROFIL  38/100

  P1 Name-Feld          teilweise  6/12   Name und Beruf, kein Suchbegriff
  P2 Bio, erste Zeile   fehlt      0/12   nur Berufsbezeichnung
  ...
```

## Schritt 3: Änderungen, in dieser Reihenfolge

Sortiert nach verlorenen Punkten, höchste zuerst. Nicht alles auf einmal umschreiben: Der
Nutzer muss jedes Feld selbst ändern.

1. **Name-Feld:** drei Varianten, jede höchstens 30 Zeichen. Zeichen zählen und angeben.
2. **Bio:** zwei Varianten, jede höchstens 150 Zeichen. Erste Zeile: für wen und was sich
   ändert. Rest: ein Beleg oder ein Angebot. Kein „Ich helfe X, Y zu erreichen“, wenn der Rest
   nicht konkret wird.
3. **Angepinnt:** welche drei vorhandenen Beiträge, mit Grund. Fehlt ein passender: als Idee in
   den Themenpool (Quelle „Profil-Check“).
4. **Highlights:** Namen, Reihenfolge, was weg kann.
5. **Link:** ein Ziel, passend zu Kaufmerkmal M4.
6. **Raster:** welche Cover einen Text brauchen (vier Wörter reichen), Hinweis auf den Skill `bild`.

Jeder Text läuft vor der Ausgabe durch `klartext`. Ohne Python Zeichenzahl schätzen und das sagen.

## Schritt 4: Speichern

1. Neue Prüfung oben in `profil.md` nach `vorlagen/profil.md`. Alte Prüfungen bleiben stehen.
2. Neu bewerten, als ob alle Änderungen umgesetzt wären, und das ehrlich angeben. Erreicht die
   Überarbeitung 84 und nicht 98, steht 84 da, mit dem, was fehlt. Meist sind das Beiträge zum
   Anpinnen, regelmäßige Stories und ein lesbares Raster. Das ist kein Text, das ist Arbeit.
3. Gab es eine frühere Prüfung: Veränderung nennen.

## Prüfung

| # | Check |
|---|---|
| PC1 | Alle zwölf Teile bewertet, keiner geschönt |
| PC2 | Name-Feld höchstens 30 Zeichen, Bio höchstens 150, Zeichenzahl angegeben |
| PC3 | Suchbegriff aus `kernkunde.md` im Name-Feld |
| PC4 | Link passt zum nächsten Schritt aus `kernkunde.md` |
| PC5 | Änderungen nach verlorenen Punkten sortiert |
| PC6 | Nichts im Profil geändert, nur Vorschläge (Grundregel G1) |
