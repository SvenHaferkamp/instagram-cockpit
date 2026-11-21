---
name: karussell
description: >
  Plant ein Instagram-Karussell von der Zeile im Redaktionsplan oder einer Idee bis zum
  fertigen Folienplan: Kernaussage, passendes Format (Liste, Schritte, Fehler, Vorher und
  Nachher, Mythos, Fallbeispiel und mehr), Titelfolie mit Hook, Folie 2 als zweiter Einstieg,
  Folientexte mit Wortgrenze, letzte Folie mit genau einem CTA, Bildidee und Alt-Text je Folie,
  Gestaltungsbriefing nach design.md für Canva, Figma oder jedes andere Werkzeug, Caption.
  Trigger: "Karussell", "Carousel", "Folien", "Slides", "Folienplan", "Wisch-Post",
  "mach daraus ein Karussell", "prüf mein Karussell", "Weiter mit [ID]" bei einer
  Karussell-Zeile.
  Nicht für Einzelbilder und Reel-Cover (Skill bild), Stories (Skill story) oder Reels
  (Skill reel). Baut keine Bilddateien und postet nichts.
argument-hint: "[ID aus dem Redaktionsplan | Idee | prüfen]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Karussell

Ein Karussell lebt von zwei Folien: der ersten, die das Wischen verdient, und der letzten, die
das Speichern oder Weiterschicken verdient. Dazwischen steht eine Idee, in Schritte zerlegt.
Eine zerschnittene Caption ist kein Karussell.

Ergebnis: eine Datei in `instagram/beitraege/` mit Folienplan, Gestaltungsbriefing je Folie,
Alt-Texten und Caption. Gestaltet wird danach von Hand, in einem Werkzeug nach Wahl.

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es:
   den Skill `instagram` (Einrichtung) vorschlagen. Ohne Einrichtung nur auf ausdrücklichen
   Wunsch arbeiten und jede Annahme mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `kernkunde.md`: Kurzfassung, der passende Kernkunde mit Kaufmerkmalen, Leitplanken
   - `stimme.md`: Ansprache, Wörter, Beweise (Abschnitt 6)
   - `design.md`: Farben, Schriften, Formate, Safe Zones, Bausteine. Fehlt sie: auf den Teil
     Design im Skill `instagram` verweisen. Will der Nutzer trotzdem weiter, Gestaltung mit
     den Maßen aus W4 und [Annahme] schreiben. Check B7 bleibt dann offen
   - `strategie.md`: Säulen und Format-Mix
   - `redaktionsplan.md`: die Zeile, falls es eine ID gibt

Fachwissen aus `../instagram/wissen/instagram-wissen.md`, nur abschnittsweise: W4 (Formate,
Maße), W5 (Hooks, Captions), W10 (Folie 2), W1 (Sends), W11 (Recht). Ableitung aus den
Kernkunden über `../instagram/wissen/kaufmerkmale.md`.

## Die Dateien

| Datei | Inhalt | Wann laden |
|---|---|---|
| [formate.md](formate.md) | Zehn Formate mit Folienplan und Ziel | Schritt 3 |
| [briefing.md](briefing.md) | Seitentypen, Wortgrenzen, Briefing je Folie, Beschnitt im Raster, Prinzipien für die Umsetzung | Schritt 5 und 7 |
| [checkliste.md](checkliste.md) | Prüfung der Texte, Prüfung nach der Gestaltung, vor dem Hochladen | Schritt 9 und für den Nutzer |
| `scripts/folien_pruefen.py` | Zählt Wörter je Folie, prüft Folienzahl, CTA, Alt-Text, Gedankenstriche | Schritt 9 |

## Ablauf

### 1. Ausgangspunkt

- **Zeile aus dem Redaktionsplan:** Arbeitstitel, Säule, Kernkunde, CTA und Notiz übernehmen.
  Status auf „in Arbeit“ setzen, Pfad in Spalte „Datei“.
- **Eigene Idee ohne Zeile:** einmal fragen, ob sie in den Redaktionsplan soll (dann nächste
  freie ID nach `ablage.md`). Sonst in der Datei `id: ohne Plan`.
- **Passt das Format?** Ein Karussell braucht eine Idee mit Abfolge, die man zweimal liest.
  Eine einzelne Aussage ist ein Einzelbild (Skill `bild`). Bewegung, Gesicht oder ein Ergebnis,
  das man entstehen sehen muss, ist ein Reel (Skill `reel`). Weniger als drei echte Punkte:
  Einzelbild vorschlagen. In einem Satz sagen und die Wahl dem Nutzer lassen.

### 2. Kernaussage und Material

Eine Aussage in einem Satz: Was weiß jemand nach dem Wischen, was er vorher nicht wusste?

Dazu klären:
- **Für wen:** genau ein Kernkunde aus `kernkunde.md` (B3).
- **Ziel:** Saves, Sends, Kommentare, Follows oder Anfrage. Aus der Säule (W3) und Kaufmerkmal
  M4. Karussells holen vor allem Saves (W4.2).
- **Material:** Fakten, Abläufe, Zahlen, Beispiele, Fotos. Nur aus den Nutzerdateien oder vom
  Nutzer (G2). Beweise nur aus `stimme.md`, Abschnitt 6.

Fehlt etwas: **einmal gesammelt fragen**, höchstens drei Fragen. Was danach fehlt, wird
`{{…}}` oder fällt weg. Lieber eine Folie weniger als eine erfundene.

### 3. Format wählen

Ein bis zwei Formate aus [formate.md](formate.md) vorschlagen, je mit einem Satz, warum es zum
Material und zum Ziel passt. Das Format folgt dem Material. Ist es schon klar, direkt weiter.

### 4. Titelfolie und Folie 2

- **Titelfolie:** Skill `hook` mit Format Karussell aufrufen, Träger ist die Titelfolie. Er
  liefert drei Varianten mit Bewertung, der Nutzer wählt. Ist `hook` nicht installiert: drei
  Varianten nach W5 selbst schreiben und `[ohne hook]` vermerken.
- **Test:** Verdient das Cover das Wischen? Es verspricht etwas Bestimmtes, öffnet eine Lücke
  und ist in Vorschaugröße lesbar. Ein bloßer Titel („Tipps zur Steuer“) verdient es nicht.
- **Folie 2 ist der zweite Hook.** Instagram zeigt nicht gewischte Karussells teils ab Folie 2
  erneut (W10, 🔴). Folie 2 hat eine eigene Überschrift, funktioniert ohne Folie 1 und ist nie
  Anlauf („Bevor wir starten …“). Gut: das Stärkste vorziehen oder sagen, was auf dem Spiel steht.

### 5. Folienplan

Den Folienplan des Formats füllen, nach den Regeln in [briefing.md](briefing.md):

- **Folienzahl nach Material:** bis zu 20 Folien sind möglich (W4.5). Eine belegte beste Zahl
  gibt es nicht, die Angaben liegen bei 5 bis 12 (W4.6, 🔴). Start: 7. Nie auffüllen.
- **Eine Aussage pro Folie**, Seitentyp je Folie, Wortgrenzen aus `briefing.md`.
- **Stärkster Punkt auf Folie 2 oder 3**, nicht am Ende. Mit jeder Folie wischen weniger weiter.
- **Jede Folie steht allein.** Wer nur sie sieht, versteht sie. Fachbegriffe auf derselben
  Folie erklären.
- **Übersicht vor dem CTA**, wenn das Format sie hat: alles auf einer Folie, das ist die
  Folie, die gespeichert und weitergeschickt wird (W1).

### 6. Letzte Folie: genau ein CTA

- Steht ein CTA im Redaktionsplan: diesen nehmen.
- Sonst nach Ziel: Wissen → speichern. Mythos, Fehler, Vergleich → weiterschicken an jemanden,
  den es betrifft (Sends, W1). Angebot → der nächste Schritt aus Kaufmerkmal M4.
- Bei M1 „Entscheider und Nutzer verschieden“: „Schick das an …“ (Kaufmerkmale, M1).
- Derselbe CTA steht am Ende der Caption. Wortlaut nach `stimme.md`.

### 7. Kurz zeigen, dann Briefing

Zuerst die Folien als nummerierte Liste zeigen, in zehn Sekunden lesbar: Seitentyp und Text.
Der Nutzer bestätigt oder ändert. Texte im Gestaltungswerkzeug zu ändern dauert länger als hier.

Nach dem OK je Folie nach [briefing.md](briefing.md): Seitentyp, Text, Schriftgröße laut
`design.md`, Bild, Safe Zone, Alt-Text. Dazu der Hinweis zum Beschnitt im Profilraster.

### 8. Caption

An den Skill `caption` übergeben, Format Karussell, mit Kernaussage, Hook, CTA und Kernkunde.
Die erste Zeile der Caption wiederholt die Titelfolie nicht, sondern ergänzt sie. Ist `caption`
nicht installiert: nach W5 und W6 schreiben und `[ohne caption]` vermerken.

### 9. Klartext und Prüfung

1. Alle Folientexte und den Alt-Text durch den Skill `klartext` (Grundregeln, „Text vor der
   Ausgabe“).
2. Läuft Python: `python3 "<Skill-Ordner>/scripts/folien_pruefen.py" "<Pfad zur Beitragsdatei>"`. Sonst dieselben
   Punkte von Hand und vermerken: „Ohne Python geprüft, Längen und Zeiten sind geschätzt.“
3. Basis-Checks B1 bis B9 und die Checks unten. Ausgabeblock nach `grundregeln.md`.

### 10. Speichern

- Datei nach `../instagram/vorlagen/beitrag.md` in `instagram/beitraege/`, Name nach
  `ablage.md`, z. B. `2026-12-03 Karussell Drei Belege für den Januar.md`.
- Abschnitt „Inhalt“: Tabelle mit allen Folien, darunter das Briefing je Folie (Aufbau in
  `briefing.md`). Abschnitt „Material“: welche Fotos vorhanden sind, welche fehlen.
- Status in der Datei: „in Arbeit“. Auf „fertig“ erst, wenn der Nutzer es sagt.
- Im Chat: Kernaussage, Folienzahl, gewählter Hook, Prüfstatus, was offen ist. Dazu der Satz:
  „Gestalte die Folien nach dem Briefing. Danach hilft dir die Checkliste in
  `checkliste.md`, Teil Gestaltung.“

## Grenzen

- Postet, plant und verschickt nichts (G1). Baut keine Bilddateien.
- Vorher und Nachher, Kundenstimmen und erkennbare Personen nur mit Einwilligung (W11.2), bei
  Gesundheit und Kosmetik W11.3 beachten.
- Fremde Karussells dienen als Muster für Aufbau, nie für Wortlaut oder Bild (G5).
- Nach dem Veröffentlichen die Reihenfolge der Folien nicht mehr ändern, wenn ein Element über
  die Nähte läuft.

## Prüfung

Basis-Checks B1 bis B9 aus `../instagram/wissen/grundregeln.md`, dazu:

| # | Check |
|---|---|
| KA1 | Eine Kernaussage in einem Satz, und das Karussell hält, was die Titelfolie verspricht. Eine Zahl im Hook passt zur Zahl der Punkte |
| KA2 | Das Cover verdient das Wischen: konkretes Versprechen, offene Lücke, lesbar in Vorschaugröße. Hook aus dem Skill `hook` oder `[ohne hook]` |
| KA3 | Folie 2 funktioniert als eigener Einstieg, ohne Folie 1 |
| KA4 | Eine Aussage pro Folie, Wortgrenzen aus `briefing.md` eingehalten |
| KA5 | Folienzahl nach Material, nicht aufgefüllt, höchstens 20 (W4.5) |
| KA6 | Stärkster Punkt auf Folie 2 oder 3 |
| KA7 | Letzte Folie hat genau einen CTA, derselbe wie in der Caption |
| KA8 | Jede Folie hat Seitentyp, Bild und Gestaltung laut `design.md`, oder [Annahme] |
| KA9 | Alt-Text mindestens für Folie 1 und jede Folie mit Foto |
| KA10 | Titeltext liegt im Bereich, den das Profilraster zeigt (`briefing.md`, Beschnitt) |
| KA11 | Caption mit Status „bereit“ aus dem Skill `caption`, oder `[ohne caption]` |
