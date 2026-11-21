---
name: caption
description: >
  Schreibt die Bildunterschrift für Reel, Karussell oder Einzelbild: erste Zeile mit
  Suchbegriff des Kernkunden, Inhalt, genau ein CTA passend zum nächsten Schritt, 3 bis 5
  Hashtags nach Größe und Alt-Text. Zeigt den sichtbaren Ausschnitt im Feed als Kasten, so wie
  ein Fremder ihn beim Scrollen sieht, und prüft die Caption mit einem Skript. Wird von reel,
  karussell und bild aufgerufen, funktioniert auch allein. Trigger: "Caption",
  "Caption schreiben", "Bildunterschrift", "Beschreibung zum Post", "Post-Text",
  "Text unter dem Beitrag", "Hashtags", "welche Hashtags", "Alt-Text", "Caption prüfen",
  "/caption".
  Nicht für den Hook im Video oder auf Folie 1 (dafür hook) und nicht für ganze Beiträge
  (dafür reel, karussell, bild, story). Nicht für LinkedIn.
argument-hint: "[Thema oder Pfad zum Beitrag] [--pruefen]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Caption

Die Caption hat zwei Aufgaben: Sie bringt Menschen zum Handeln, und sie wird gefunden, in der
Instagram-Suche und bei Google (W2.5). Beides entscheidet sich im sichtbaren Teil vor „mehr“.

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es:
   auf den Skill `instagram` (Einrichtung) verweisen. Ohne Einrichtung nur auf ausdrücklichen
   Wunsch weiter, jede Annahme mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `kernkunde.md`: Kernkunde des Beitrags, **Suchbegriffe**, Kaufmerkmale (vor allem M4),
     Ort, Leitplanken
   - `stimme.md`: Ansprache, Emojis, Wörter, feste CTA-Formulierungen, Beweise
   - `strategie.md`: Säule und ihre Hashtags
   - die Datei des Beitrags in `beitraege/`, falls es sie gibt, oder die Zeile im
     `redaktionsplan.md`

Fachwissen: `../instagram/wissen/instagram-wissen.md`, nur W5 (Captions), W6 (Hashtags), W8
(Weg zur Anfrage) und W11 (Recht). CTA nach `../instagram/wissen/kaufmerkmale.md`, M1 und M4.
Eigenes Wissen dieses Skills: `aufbau.md` (Caption bauen), `hashtags.md` (Hashtags wählen).

## Ablauf

### 1 Kontext klären

Aus Beitragsdatei, Redaktionsplan oder dem aufrufenden Skill übernehmen, sonst einmal gesammelt
fragen:

| Angabe | Wofür |
|---|---|
| Format: Reel, Karussell, Einzelbild | entscheidet die Aufgabe der ersten Zeile |
| Thema, Säule, Kernkunde | Suchbegriff, Hashtags, Ton |
| Hook im Bild (Text im Video, auf Folie 1, auf dem Bild) | die erste Zeile greift ihn auf und wiederholt ihn nicht |
| Ziel des Beitrags: Sends, Saves, Kommentare, Anfrage | CTA |
| Comment-to-DM eingerichtet? | nur dann ein Kommentar-Stichwort (W8.2) |

Ruft `reel`, `karussell` oder `bild` den Skill auf, liegt das alles schon vor. Nicht neu fragen.

### 2 Aufgabe der ersten Zeile festlegen

`aufbau.md`, Abschnitt „Zwei Aufgaben“. Kurz gesagt: Beim Reel trägt das Video den Hook, die
Caption führt weiter. Beim Einzelbild und Karussell ist die erste Zeile selbst ein Hook. Fehlt
dort ein Hook, den Skill `hook` mit dem Träger „Caption vor mehr“ aufrufen. Im Output in einem
Satz sagen, welche Aufgabe gilt.

### 3 Schreiben

Aufbau, CTA-Wahl, Alt-Text und Pflichtangaben stehen in `aufbau.md`. Die Kernpunkte:

- **Erste Zeile:** Suchbegriff aus `kernkunde.md` natürlich im ersten Satz (W5.5 🔴), der
  Gedanke ist vor der Grenze von etwa 125 Zeichen fertig (W5.2 🟡)
- **Inhalt:** eine Idee, kurze Absätze, nur Belege aus `stimme.md` oder vom Nutzer (G2)
- **Genau ein CTA** (B8), abgeleitet aus Ziel und Kaufmerkmal M4
- **Hashtags:** 3 bis 5 nach `hashtags.md`, am Ende
- **Alt-Text** bei Einzelbild und Karussell
- Länge höchstens 2.200 Zeichen (W5.3). Kurz ist erlaubt, wenn der Inhalt kurz ist

### 4 Durch `klartext`

Den Entwurf vor der Prüfung durch den Skill `klartext` schicken. Captions sind kurz, jede
Floskel fällt auf. Ohne `klartext`: Basis-Check B6 von Hand, `[ohne klartext]` vermerken.

### 5 Prüfen mit dem Skript

Caption in eine Datei schreiben (Arbeitsordner oder temporär, nie in den Skill-Ordner) und
prüfen:

```bash
python3 "<Skill-Ordner>/scripts/caption_pruefen.py" caption.txt --suchbegriffe "steuererklärung selbstständig,steuerberaterin münster"
```

Das Skript zeigt den Feed-Ausschnitt als Kasten und gibt je Prüfung OK oder WARNUNG aus. Jede
WARNUNG beheben oder offen begründen, warum sie bleibt (z. B. erster Satz läuft bewusst als
Spannungsbogen über die Grenze). Namen und Orte erkennt das Skript nicht sicher: die prüft
Claude selbst.

**Ohne Python:** dieselben Punkte von Hand prüfen (Liste in `aufbau.md`, Abschnitt „Prüfung von
Hand“), den Kasten mit geschätzter Grenze zeichnen und schreiben: „Ohne Python geprüft, Längen
und Zeiten sind geschätzt.“

### 6 Liefern

```
## Caption: [Thema]

Format: [Reel / Karussell / Einzelbild] · Aufgabe der ersten Zeile: [weiterführen / Hook]
Kernkunde: [Name] · Suchbegriff: [Begriff] · Ziel: [Sends / Saves / Kommentare / Anfrage]

SO SIEHT ES IM FEED AUS
+--------------------------------------------------+
| [erste etwa 125 Zeichen, an der Grenze           |
|  abgeschnitten]                                  |
+------------------------------------------ … mehr +

---
[Caption, einfügefertig, Hashtags am Ende]
---

Alt-Text: [bei Einzelbild und Karussell]
Hashtags: [jeder mit Größe klein / mittel / groß, geschätzt]
Zeichen: [N] von 2.200 · CTA: [welcher]
Skript: [Ergebnis oder „Ohne Python geprüft …“]

Prüfung: [bereit / überarbeiten / blockiert]
Nein bei: …
Offen: …
```

### 7 Ablegen

- **Aufgerufen von `reel`, `karussell`, `bild`:** Block zurückgeben. Der aufrufende Skill
  schreibt ihn in die Beitragsdatei.
- **Direkt, zu einem Beitrag mit Datei in `beitraege/`:** Abschnitt „Caption“ der Datei
  füllen. Steht dort schon eine Caption: vorher sagen, was sich ändert (G7).
- **Direkt, zu einer Zeile im Redaktionsplan ohne Datei:** Datei nach
  `../instagram/vorlagen/beitrag.md` anlegen, Name laut `ablage.md`, nur Kern und Caption
  füllen, Status „in Arbeit“. Im Redaktionsplan die Spalte Datei eintragen.
- **Ohne Bezug** (z. B. „Prüf mal meine Caption“): im Chat liefern, Datei nur auf Wunsch.

## Prüfung

Basis-Checks B1 bis B9 aus `grundregeln.md` (B7 entfällt, wenn kein Text im Bild betroffen
ist), dazu:

| # | Check |
|---|---|
| C1 | Gedanke im sichtbaren Teil fertig, oder bewusst als Spannungsbogen über die Grenze gesetzt und begründet |
| C2 | Suchbegriff aus `kernkunde.md` im ersten Satz, natürlich formuliert |
| C3 | Beim Reel wiederholt die erste Zeile den Hook im Video nicht wörtlich |
| C4 | Etwas Konkretes im sichtbaren Teil: Zahl, Name, Ort, Ergebnis oder Zitat, belegt |
| C5 | CTA passt zu Ziel und Kaufmerkmal M4. Kommentar-Stichwort nur mit eingerichtetem Comment-to-DM |
| C6 | 3 bis 5 Hashtags nach Größe, alle passend zum Inhalt, keiner im sichtbaren Teil |
| C7 | Kein Link im Text, kein Verweis auf andere Plattformen |
| C8 | Alt-Text bei Einzelbild und Karussell, sachlich, mit Suchbegriff |
| C9 | Werbekennzeichnung (W11.1) und Musikangabe, falls nötig |

Status und Ausgabeblock wie in `grundregeln.md`.

## Grenzen

- Postet nichts (G1). Der Nutzer kopiert die Caption selbst.
- Keine Hashtag-Blöcke zum ewigen Einfügen. Sets wechseln je Thema (`hashtags.md`).
- Keine Beitragszahlen von Hashtags erfinden. Größen sind geschätzt und so markiert.
