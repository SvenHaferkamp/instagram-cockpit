---
name: story
description: >
  Plant Instagram-Story-Abfolgen, meist 3 bis 7 Slides: Ziel (Bindung, eine Frage beantworten,
  zum nächsten Schritt führen), welcher Sticker wofür (Umfrage, Frage, Quiz, Link, Countdown,
  Slider und mehr), Text, Bild oder Video und Safe Zone je Slide. Macht aus den drei
  Story-Stichworten einer Woche im Redaktionsplan fertige Abfolgen. Fordert Story-Grafiken beim
  Skill bild an.
  Trigger: "Story", "Stories", "Story-Abfolge", "was poste ich in meiner Story",
  "Story für diese Woche", "Stories der Woche", "welcher Sticker", "Umfrage in der Story",
  "Story planen", "verkaufen über Stories".
  Nicht für Feed-Beiträge (Skills karussell, bild, reel), nicht für Antworten auf
  Nachrichten oder DM-Abläufe. Postet nichts.
argument-hint: "[Stichwort | Woche | KW]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Story

Der Feed bringt Fremde, Stories halten die, die schon folgen. Hier entscheidet jemand, ob er
dem Account vertraut und ob er den nächsten Schritt geht. Es geht um Nähe, nicht um Reichweite:
Stories haben einen eigenen Algorithmus und erreichen vor allem Follower (W1.3, W4, Umsetzung).

Ergebnis: eine Datei je Abfolge in `instagram/beitraege/`, mit Ziel, Slides, Sticker und
Briefing.

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es:
   den Skill `instagram` (Einrichtung) vorschlagen. Ohne Einrichtung nur auf ausdrücklichen
   Wunsch arbeiten und jede Annahme mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `kernkunde.md`: Kurzfassung, Kernkunde mit Kaufmerkmalen (vor allem M4 und Ort),
     Einwände, Leitplanken
   - `stimme.md`: Ansprache, wer sich zeigt (Abschnitt 4), Beweise (Abschnitt 6)
   - `design.md`: Schriften, Farben, Safe Zone Story (Abschnitt 7), Textfeld auf Foto. Fehlt
     sie: auf den Teil Design im Skill `instagram` verweisen. Will der Nutzer trotzdem weiter,
     Safe Zone aus W4 nehmen und Gestaltung mit [Annahme] schreiben
   - `redaktionsplan.md`: Abschnitt „Stories“ mit den Stichworten der Woche, dazu die
     Beiträge im Feed derselben Woche
   - `strategie.md`: wie oft Stories laufen und mit welchem Ziel

Fachwissen aus `../instagram/wissen/instagram-wissen.md`, nur abschnittsweise: W1.3
(Algorithmen), W4 (Maße, Safe Zone), W8 (Weg zur Anfrage), W11 (Recht). Ableitung über
`../instagram/wissen/kaufmerkmale.md`, vor allem M4.

## Die Dateien

| Datei | Inhalt | Wann laden |
|---|---|---|
| [abfolgen.md](abfolgen.md) | Grundform, Abfolgen nach Ziel, Wochenrhythmus | Schritt 2 und 3 |
| [sticker.md](sticker.md) | Welcher Sticker wofür, wo er sitzt, was mit den Antworten passiert | Schritt 4 |

## Ablauf

### 1. Ausgangspunkt

- **Woche:** die drei Stichworte der Kalenderwoche aus `redaktionsplan.md`. Daraus drei
  Abfolgen, eine davon führt zum nächsten Schritt (`abfolgen.md`, Wochenrhythmus). Der Nutzer
  kann einzelne Tage auswählen.
- **Einzelne Story:** Thema vom Nutzer, oder ein Anlass: neuer Beitrag, Termin, Frage aus dem
  Alltag.
- **Kein Stichwort, kein Thema:** zwei Vorschläge aus dem, was diese Woche im Feed läuft, und aus
  den Einwänden in `kernkunde.md`. Der erste ist die Empfehlung (G10).

### 2. Ziel

Genau ein Ziel pro Abfolge, nach [abfolgen.md](abfolgen.md):

| Ziel | Wann |
|---|---|
| Bindung | Follower sollen den Menschen hinter dem Account kennen. Säule Mensch |
| Frage beantworten | ein Einwand oder eine Frage aus `kernkunde.md`, die vor dem Kauf steht |
| Zum nächsten Schritt führen | der nächste Schritt aus Kaufmerkmal M4: DM, Termin, Besuch, Kauf, Erstgespräch, Bewerbung |

Dazu: für welchen Kernkunden (B3).

### 3. Abfolge

Grundform und Varianten in [abfolgen.md](abfolgen.md). Meist 3 bis 7 Slides
[Erfahrungswert, 🔴]. Je Slide:

- **Bild oder Video:** konkret, eigenes Material. Slide 1 mit Gesicht, Händen oder etwas, das
  gerade passiert.
- **Text im Bild:** höchstens zwei Zeilen, etwa 12 Wörter [Erfahrungswert, 🔴]. Eine Idee pro Slide.
- **Gesprochen** (bei Video): ein Satz, in der Stimme aus `stimme.md`.
- **Sticker:** falls auf diesem Slide.

Braucht ein Slide eine gestaltete Grafik (Textfolie, Ankündigung, Hintergrund für einen
Sticker): beim Skill `bild` als Story-Grafik anfordern und das Briefing übernehmen.

### 4. Sticker

Ein Sticker, der etwas verlangt, pro Abfolge. Welcher, entscheidet das Ziel, nach
[sticker.md](sticker.md). Er sitzt dort, wo noch viele zuschauen, meist auf Slide 3 bis 5, nicht
ganz am Ende [Erfahrungswert, 🔴]. Ort- und Erwähnungs-Sticker zählen nicht mit.

### 5. Safe Zone und Gestaltung

- **Maß:** 1080 × 1920 (W4).
- **Text und Sticker** im Bereich von y 288 bis y 1440: oben etwa 15 % und unten etwa 25 % frei
  (W4). Gilt `design.md`, Abschnitt 7, etwas anderes: `design.md`.
- **Schrift, Farben, Textfeld** aus `design.md`. In der App gesetzte Texte dürfen schlichter
  sein, dann im Briefing „Text in der App, Schrift {{…}}“.

### 6. Klartext, Prüfung, Speichern

1. Alle Texte im Bild und gesprochenen Sätze durch den Skill `klartext`.
2. Basis-Checks und die Checks unten. Ohne Python Wörter zählen und vermerken: „Ohne Python
   geprüft, Längen und Zeiten sind geschätzt.“
3. Speichern nach `../instagram/vorlagen/beitrag.md` in `instagram/beitraege/`, eine Datei je
   Abfolge, z. B. `2026-12-02 Story Wie ein Ersttermin abläuft.md`.
   - Frontmatter: `format: Story`, `id: Story KW {{Nummer}}`, weil Stories keine Zeile mit ID
     im Redaktionsplan haben.
   - Abschnitt „Hook“: der Text auf Slide 1.
   - Abschnitt „Inhalt“: Ziel, Tabelle der Slides, Briefing, darunter „Nach der Story“.
   - Abschnitt „Caption“: „entfällt“.
4. Im Redaktionsplan, Abschnitt „Stories“, hinter das Stichwort den Dateinamen in Klammern.
5. Im Chat: Ziel, Zahl der Slides, Sticker, was offen ist (Material, Einwilligung).

**Tabelle im Abschnitt „Inhalt“:**

```
Ziel: Frage beantworten · Kernkunde: {{…}} · Slides: 5 · Sticker: Quiz auf Slide 3

| Slide | Bild oder Video | Text im Bild | Gesprochen | Sticker |
|---|---|---|---|---|
| 1 | Video: Hände legen Unterlagen auf den Tisch | Das fragt fast jeder beim ersten Termin | | |
```

**Nach der Story:** ein Satz, was mit den Antworten passiert (`sticker.md`, Antworten). Antworten
auf deine Story kommen als Nachricht in deinen DMs an. Wie du darauf antwortest, gehört nicht zu
diesem Skill.

## Grenzen

- Postet nichts, setzt keine Sticker, beantwortet keine Nachrichten (G1).
- Keine DM-Abläufe und keine Antworttexte für Nachrichten.
- Erkennbare Personen und Kunden nur mit Einwilligung (W11.2). Erwähnungen nur, wenn die Person
  einverstanden ist.
- Partner oder bezahlt: als Werbung kennzeichnen (W11.1).
- Kein Druck, keine künstliche Verknappung, auch nicht beim Countdown.

## Prüfung

Basis-Checks B1 bis B8 aus `../instagram/wissen/grundregeln.md`. B9 entfällt, Stories brauchen
keine Hashtags. Dazu:

| # | Check |
|---|---|
| SO1 | Genau ein Ziel, und jeder Slide dient ihm |
| SO2 | 3 bis 7 Slides, oder Abweichung begründet. Eine Idee pro Slide |
| SO3 | Slide 1 zeigt ein Gesicht, Hände oder etwas, das gerade passiert. Keine bloße Textfläche |
| SO4 | Genau ein Sticker, der etwas verlangt, passend zum Ziel nach `sticker.md` |
| SO5 | Der Sticker sitzt dort, wo noch viele zuschauen, nicht erst auf dem letzten von sieben Slides |
| SO6 | Text je Slide höchstens zwei Zeilen, Text und Sticker im Bereich y 288 bis 1440 |
| SO7 | Bild oder Video je Slide konkret beschrieben, eigenes Material oder als „Dreh nötig“ markiert |
| SO8 | Wochenplanung: genau eine der drei Abfolgen führt zum nächsten Schritt aus M4 |
| SO9 | Ein eigener Feed-Beitrag wird nie ohne eigenen Satz geteilt |
| SO10 | „Nach der Story“ sagt, was mit den Antworten passiert |
