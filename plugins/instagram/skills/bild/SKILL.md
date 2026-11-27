---
name: bild
description: >
  Plant Einzelbild-Posts und Reel-Cover für Instagram: Kernaussage, wenige Wörter Text im Bild
  mit Hook, Bildidee (eigenes Foto bevorzugt: Motiv, Perspektive, was im Bild passiert),
  Gestaltungsbriefing nach design.md für Canva, Figma oder jedes andere Werkzeug und Alt-Text.
  Prüft, ob ein Cover im Profilraster in Vorschaugröße lesbar ist und ins Raster passt. Schreibt
  auf Wunsch einen Bildprompt für KI-Bilder, wenn design.md sie erlaubt. Liefert auch
  Story-Grafiken, wenn der Skill story sie anfordert.
  Trigger: "Einzelbild", "Bildpost", "Foto-Post", "Reel-Cover", "Cover für mein Reel",
  "Titelbild fürs Reel", "Bildidee", "was soll ich fotografieren", "Bildprompt",
  "Raster aufräumen", "neue Cover", "Weiter mit [ID]" bei einer Bild-Zeile.
  Nicht für Karussells (Skill karussell), Story-Abfolgen (Skill story) oder Reel-Skripte
  (Skill reel). Erzeugt keine Bilder und postet nichts.
argument-hint: "[ID | Einzelbild | Cover | Raster | Bildprompt]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Bild

Ein Einzelbild hat eine Aussage, ein Cover hat eine Aufgabe: im Raster in Vorschaugröße sagen,
worum es geht. Beide tragen wenige Wörter und ein Bild, das etwas zeigt, das gerade passiert.

Ergebnis: Text im Bild, Bildidee, Gestaltungsbriefing und Alt-Text, gespeichert in
`instagram/beitraege/`. Gestaltet wird danach von Hand, in einem Werkzeug nach Wahl.

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es:
   den Skill `instagram` (Einrichtung) vorschlagen. Ohne Einrichtung nur auf ausdrücklichen
   Wunsch arbeiten und jede Annahme mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `kernkunde.md`: Kurzfassung, der passende Kernkunde mit Kaufmerkmalen, Leitplanken
   - `stimme.md`: Ansprache, wer sich zeigt (Abschnitt 4), Beweise (Abschnitt 6)
   - `design.md`: Farben, Schriften, Bildstil mit Regel zu KI-Bildern (Abschnitt 5), Formate,
     Safe Zones, Bausteine. Fehlt sie: auf den Teil Design im Skill `instagram` verweisen. Will
     der Nutzer trotzdem weiter, Gestaltung mit den Maßen aus W4 und [Annahme] schreiben. Check
     B7 bleibt dann offen. KI-Bilder gelten ohne `design.md` als nicht erlaubt
   - `redaktionsplan.md`: die Zeile, falls es eine ID gibt
   - `profil.md`: letzte Bewertung von P7 (Raster lesbar), falls vorhanden

Fachwissen aus `../instagram/wissen/instagram-wissen.md`, nur abschnittsweise: W4 (Formate,
Maße, Safe Zones), W2 (Profil, Raster), W5 (Hooks), W10 (Cover nachträglich ändern), W11
(Recht, KI-Bilder).

## Die Dateien

| Datei | Inhalt | Wann laden |
|---|---|---|
| [bildidee.md](bildidee.md) | Foto planen, Motiv und Perspektive, KI-Bilder und Bildprompt, Alt-Text | Schritt 4 |
| [cover-und-raster.md](cover-und-raster.md) | Reel-Cover, Blick aufs Profilraster, Story-Grafik | Modus Cover, Raster, Story-Grafik |

## Modus

| Lage | Modus |
|---|---|
| Zeile mit Format „Bild“ oder „Mach einen Bildpost zu …“ | **Einzelbild**: alle Schritte |
| „Cover für mein Reel“, oder der Skill `reel` übergibt | **Reel-Cover**: Schritte 1 bis 6, Cover nach `cover-und-raster.md` |
| „Raster aufräumen“, „neue Cover“, Hinweis aus dem Profil-Check | **Raster**: `cover-und-raster.md`, Abschnitt Raster |
| Der Skill `story` fordert eine Grafik an | **Story-Grafik**: `cover-und-raster.md`, Abschnitt Story-Grafik. Ergebnis geht an `story` zurück |
| „Schreib mir einen Bildprompt“ | **Bildprompt**: `bildidee.md`, Abschnitt KI-Bilder |

## Ablauf

### 1. Ausgangspunkt

- **Zeile aus dem Redaktionsplan:** Arbeitstitel, Säule, Kernkunde, CTA und Notiz übernehmen.
  Status auf „in Arbeit“ setzen, Pfad in Spalte „Datei“.
- **Eigene Idee ohne Zeile:** einmal fragen, ob sie in den Redaktionsplan soll (nächste freie
  ID nach `ablage.md`). Sonst in der Datei `id: ohne Plan`.
- **Passt ein Einzelbild?** Einzelbilder verlieren an Bedeutung (W4.4) und holen weniger
  Saves als Karussells (W4.2). Gut für: eine Aussage, eine Ankündigung, ein starkes Foto, ein
  Zitat, eine Haltung. Hat das Thema drei oder mehr Punkte: Karussell vorschlagen. Braucht es
  Bewegung: Reel. In einem Satz sagen, der Nutzer entscheidet.

### 2. Kernaussage

Eine Aussage in einem Satz. Dazu: für welchen Kernkunden (B3), welches Ziel (Säule nach W3,
Kaufmerkmal M4), welcher CTA. Beim Reel-Cover: die Aussage des Reels, aus seiner Beitragsdatei.

Fehlt Material: einmal gesammelt fragen, höchstens drei Fragen (G2).

### 3. Text im Bild

- **Wenige Wörter.** Einzelbild: Hauptzeile höchstens 8 Wörter, optional eine Unterzeile mit
  höchstens 12. Reel-Cover: höchstens 6 Wörter, oft reichen vier. Story-Grafik: höchstens zwei
  Zeilen. Richtgrenzen dieses Skills [Erfahrungswert, 🔴].
- **Hook über den Skill `hook`**, Format Einzelbild oder Reel-Cover, Träger ist der Text im
  Bild. Drei Varianten, der Nutzer wählt. Ist `hook` nicht installiert: drei Varianten nach W5
  selbst schreiben und `[ohne hook]` vermerken.
- **Beim Reel-Cover** muss der Text nicht der gesprochene Hook sein. Er beantwortet im Raster:
  Worum geht es in diesem Reel? Ein Thema schlägt einen Witz.
- **Ohne Text** geht, wenn das Foto allein die Aussage trägt. Beim Reel-Cover nur mit Grund
  (Profil-Check P7).

### 4. Bildidee

Nach [bildidee.md](bildidee.md): eigenes Foto zuerst, Motiv, Perspektive, was im Bild passiert,
Licht, freie Fläche für den Text. Ist ein Foto vorhanden: prüfen, ob es passt, und sagen, wo der
Text hinkommt. Fehlt eins: eine kurze Anleitung zum Fotografieren.

KI-Bilder nur, wenn `design.md` sie erlaubt, immer mit Kennzeichnung (W11.4).

### 5. Gestaltungsbriefing

Alle Werte aus `design.md`:

```
Format: 1080 × 1440 (Einzelbild) · 1080 × 1920 (Reel-Cover, Story)
Safe Zone: {{aus design.md, Abschnitt 7}}
Text: „…“ · Schrift {{…}}, {{px}} · Farbe {{Hex}} · Akzent: {{Wort}} in {{Hex}}
Lage des Texts: {{oben links, mittig …}}, nie im Gesicht
Bild: {{Foto oder Grafik, Ausschnitt}}
Textfeld auf Foto: {{laut design.md, Abschnitt 8}}
Logo: {{laut design.md, Abschnitt 4}}
Vorschau-Test: auf etwa 360 px Breite verkleinert lesbar
```

Fehlt ein Wert in `design.md`: [Annahme] und offener Punkt. Schrift dann nicht unter 40 px im
1080 breiten Bild [Annahme, 🔴]. Text lieber kürzen als kleiner machen.

### 6. Alt-Text

Für jedes Einzelbild, nach [bildidee.md](bildidee.md), Abschnitt Alt-Text. Reel-Cover brauchen
keinen eigenen Alt-Text.

### 7. Caption

Nur beim Einzelbild: an den Skill `caption` übergeben, Format Einzelbild. Beim Einzelbild trägt
die Caption mehr als beim Karussell, weil das Bild nur wenige Wörter hat. Ist `caption` nicht
installiert: nach W5 und W6 schreiben und `[ohne caption]` vermerken.

### 8. Klartext, Prüfung, Speichern

1. Text im Bild und Alt-Text durch den Skill `klartext`.
2. Basis-Checks und die Checks unten. Ohne Python Wörter zählen und vermerken: „Ohne Python
   geprüft, Längen und Zeiten sind geschätzt.“
3. Speichern nach `../instagram/vorlagen/beitrag.md` in `instagram/beitraege/`:
   - **Einzelbild:** eigene Datei, z. B. `2026-12-05 Bild Warum wir samstags zu haben.md`.
     Abschnitt „Inhalt“: Text im Bild, Bildidee, Briefing.
   - **Reel-Cover:** in die Beitragsdatei des Reels, Abschnitt `## Reel-Cover`. Vorher sagen,
     was sich in der Datei ändert (G7). Gibt es noch keine: Datei des Reels nach der Vorlage
     anlegen, im Abschnitt „Inhalt“ `{{Skript über den Skill reel}}`.
   - **Story-Grafik:** zurück an den Skill `story`, der sie in seine Datei schreibt.
4. Status in der Datei „in Arbeit“. Auf „fertig“ erst, wenn der Nutzer es sagt.
5. Im Chat: Text im Bild, Bildidee in zwei Sätzen, Prüfstatus, was offen ist.

## Grenzen

- Erzeugt keine Bilder. Ein Bildgenerator ist nie Pflicht. Postet, plant und verschickt nichts (G1).
- Erkennbare Personen nur mit Einwilligung (W11.2). Gesundheit und Kosmetik: W11.3.
- Fremde Fotos und Grafiken nie übernehmen, auch nicht „nur als Vorlage“ abzeichnen (G5).
- Originalfotos nie verändern, Bearbeitungen als Kopie (`ablage.md`).

## Prüfung

Basis-Checks B1 bis B9 aus `../instagram/wissen/grundregeln.md`. Beim Reel-Cover gelten B8 und
B9 für das Reel, nicht für das Cover. Dazu:

| # | Check |
|---|---|
| BD1 | Eine Kernaussage in einem Satz, das Bild zeigt sie |
| BD2 | Text im Bild in der Wortgrenze, Hook aus dem Skill `hook` oder `[ohne hook]` |
| BD3 | Lesbar in Vorschaugröße: auf etwa 360 px Breite verkleinert klar |
| BD4 | Reel-Cover: Text im sicheren Bereich nach `cover-und-raster.md` |
| BD5 | Bildidee konkret: Motiv, Perspektive, was passiert, Licht, Fläche für Text. Eigenes Foto vorgeschlagen |
| BD6 | Gestaltung laut `design.md`, oder Werte mit [Annahme] |
| BD7 | KI-Bild nur, wenn `design.md` es erlaubt, gekennzeichnet, nie als echtes Foto, nie Personen oder Ergebnisse (W11.4) |
| BD8 | Einzelbild: Alt-Text vorhanden, beschreibt Bild und Text |
| BD9 | Cover passt ins Raster: gleicher Aufbau wie die anderen Cover, sagt allein, worum es geht (P7) |
| BD10 | Einzelbild: Caption mit Status „bereit“ aus dem Skill `caption`, oder `[ohne caption]` |
