---
name: reel
description: >
  Macht aus einer Idee oder einer Zeile im Redaktionsplan ein fertiges Reel-Paket bis zum
  Drehplan: Kernaussage, Hook (über den Skill hook), Skript zum Sprechen, Texte im Bild,
  Beat-Sheet mit Zeitmarken, Ende mit Loop, CTA, Cover-Text (an bild), Caption (an caption) und
  Drehhinweise mit Einstellungen, Material und Sprecher. Auch für Reels ohne Sprache wie
  Vorher und Nachher, Behandlung oder Produkt. Speichert in instagram/beitraege/.
  Trigger: "Reel", "Reel schreiben", "Reel-Skript", "Skript fürs Reel", "Video-Skript",
  "neues Reel", "Drehplan", "Beat-Sheet", "was sag ich im Reel", "Weiter mit [ID]" bei einer
  Reel-Zeile im Redaktionsplan, "/reel".
  Schneidet keine Videos. Nur Hooks: Skill hook. Stories: Skill story. Nicht für LinkedIn.
argument-hint: "[Idee | ID aus dem Redaktionsplan]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Reel

Reels erreichen Leute, die dem Account noch nicht folgen (W4.1, 🟡). Ein Reel wird in den ersten
drei Sekunden entschieden und in den nächsten fünf gehalten. Dieser Skill liefert alles, was man
zum Drehen braucht. Das Paket endet beim Drehplan.

## Vor jedem Lauf

1. `../instagram/wissen/grundregeln.md` lesen. Gilt immer.
2. `../instagram/wissen/ablage.md` lesen und `instagram/` im Arbeitsordner suchen. Fehlt es: auf
   den Skill `instagram` (Einrichtung) verweisen. Ohne Einrichtung nur auf ausdrücklichen Wunsch
   arbeiten, jede Annahme mit [Annahme] markieren.
3. Nutzerdateien lesen:
   - `kernkunde.md`: Kernkunde, Problem, Einwände, Kaufmerkmale, Leitplanken
   - `stimme.md`: Ansprache, Wörter, Haltung, Beweise (Abschnitt 6), Hooks (Abschnitt 7) und
     Abschnitt 4 „Wer sich zeigt“ mit Sprechtempo
   - `design.md`: Safe Zones, Schrift und Farben für Texte im Bild, Reel-Cover
   - `strategie.md`: Säule und ihr Zweck
   - `redaktionsplan.md`: die Zeile, wenn eine ID genannt ist

Fachwissen: `../instagram/wissen/instagram-wissen.md`, Abschnitte W1, W4, W5, W10 und W11, nur
diese laden. Reel-Handwerk: `aufbau.md`. Dreh: `drehplan.md`.

## Ablauf

### Schritt 1: Auftrag klären

**Aus dem Redaktionsplan** („Weiter mit 2612-03“): ID, Datum, Säule, Kernkunde, Arbeitstitel,
CTA und Notiz aus der Zeile übernehmen. Ist das Format der Zeile kein Reel: an den passenden
Skill übergeben. Status der Zeile auf „in Arbeit“, Pfad der Datei in Spalte „Datei“
(`../instagram/redaktionsplan.md`, „Status per Satz“). Vorher kurz sagen, was sich ändert.

**Aus einer Idee:** Kernkunde und Säule vorschlagen, kurz bestätigen lassen. Kein Datum: die
Datei bekommt das heutige Datum, im Chat sagen, dass es keine Zeile im Plan gibt.

**Kernaussage** in einem Satz festhalten. Ist die Idee dünn, nicht aufblasen. Eine gesammelte
Frage: Was ist passiert, wem, und was hat es gekostet oder gebracht? Ein Reel braucht eine
konkrete, wahre Sache.

### Schritt 2: Typ und Länge

Typ und Ziellänge nach `aufbau.md`, Abschnitt „Typ und Länge“ (W4.7). Wer spricht und ob mit
Gesicht, Stimme oder ohne Sprache: `stimme.md`, Abschnitt 4, Folgen in `drehplan.md`.

### Schritt 3: Hook

Skill `hook` aufrufen mit Kernaussage, Format „Reel“, Material, Kernkunde und Ziel. Der Nutzer
wählt eine Variante. Gesprochener Satz, Text im Bild, Bild in Sekunde 0, Payoff und Kürzel des
Musters kommen unverändert ins Skript. Die Testvariante wandert in den Drehplan (zweiter Take).

Ist `hook` nicht installiert: drei Varianten selbst schreiben, die Prüfung aus
`grundregeln.md` anwenden und `[ohne Hook-Skill]` vermerken.

### Schritt 4: Skript

Nach `aufbau.md`, Abschnitte „Abschnitte und Zeiten“ und „Skript zum Sprechen“. Drei Spuren je
Beat: Gesprochen, Im Bild, Visuell. Bei Reels ohne Sprache nur Im Bild und Visuell.

### Schritt 5: Texte im Bild

Eigene Liste mit Zeit, Text und Platz nach `aufbau.md`, Abschnitt „Texte im Bild“.

### Schritt 6: Beat-Sheet

Die Zeilen in eine Textdatei außerhalb von `instagram/` schreiben (z. B. im temporären Ordner),
eine Zeile pro Beat. Aufbau der Datei: Kopf von `scripts/beats.py`. Dann:

```
python3 "<Skill-Ordner>/scripts/beats.py" skript.txt --ziel [Sekunden] --wpm [Tempo aus stimme.md]
```

Ohne Tempo in `stimme.md`: `--wpm` weglassen, das Skript rechnet mit 150. Jeden Befund beheben
und neu prüfen, bis keiner offen ist. Lässt sich ein Befund nicht beheben (z. B. Bild-Loop bei
einem Reel ohne Sprache), ihn mit Grund als akzeptiert vermerken.

| Befund | Grenze | Was tun |
|---|---|---|
| Hook zu lang | über 3 s (W5.1) | kürzen oder auf zwei Beats teilen |
| Einstellung zu lang | über 4 s ohne Wechsel | Zeile teilen oder Bild innerhalb wechseln |
| Abschnitt ohne Konkretes | drei Beats ohne Zahl, Zeit, Zitat, Beispiel oder Bildanweisung | eine konkrete Sache einbauen |
| Kein Loop | Ende greift kein Wort aus dem Hook auf | Ende auf den Anfang zurückführen (`aufbau.md`, „Loop“) |
| Länge | mehr als 20 % neben dem Ziel | kürzen oder bewusst kurz drehen |
| Füll-Einstieg | Begrüßung, Vorrede, „Stopp“ | streichen |

**Ohne Python:** Wörter je Zeile zählen, durch Tempo pro Sekunde teilen (150 Wörter pro Minute
sind 2,5 Wörter pro Sekunde), Zeiten aufaddieren, dieselben sechs Befunde prüfen und schreiben:
„Ohne Python geprüft, Längen und Zeiten sind geschätzt.“

### Schritt 7: Loop und CTA

Loop nach `aufbau.md`, Abschnitt „Loop“. Genau ein CTA nach `aufbau.md`, Abschnitt „CTA“.

### Schritt 8: Cover-Text

Übergabe an den Skill `bild` für ein Reel-Cover mit Kernaussage, Hook und Standbild aus dem
Drehplan. Er liefert Cover-Text und Briefing nach `design.md`. Ist `bild` nicht installiert:
Cover-Text mit 3 bis 5 Wörtern selbst vorschlagen (`../hook/traeger.md`), Motiv in einem Satz,
`[ohne bild]` vermerken.

### Schritt 9: Caption

Übergabe an den Skill `caption` mit Kernaussage, Hook, CTA, Kernkunde und Format „Reel“. Die
erste Zeile ergänzt den Hook, sie wiederholt ihn nicht. Ist `caption` nicht installiert:
Abschnitt „Caption“ als `{{Caption offen}}` stehen lassen und auf den Skill hinweisen.

### Schritt 10: Drehplan

Nach `drehplan.md`: wer spricht, Einstellungen pro Beat, Material und Set, Einwilligung, Takes,
Notizen für den Schnitt.

### Schritt 11: Text prüfen lassen

Skript, Texte im Bild und CTA laufen durch den Skill `klartext`. Ist er nicht installiert:
Basis-Checks trotzdem anwenden, `[ohne klartext]` vermerken. Danach den gesprochenen Text laut
lesen lassen: Wo der Sprecher stolpert, ist der Satz falsch.

### Schritt 12: Prüfen

Basis-Checks B1 bis B9 aus `grundregeln.md`, dazu:

| # | Check |
|---|---|
| R1 | Hook kommt aus dem Skill `hook` mit Status bereit, oder ist als `[ohne Hook-Skill]` markiert |
| R2 | Genau eine Kernaussage |
| R3 | Kein Füll-Einstieg |
| R4 | Länge passt zu Typ und Ziel (W4.7), höchstens 20 % daneben |
| R5 | Beat-Sheet ohne offene Befunde, oder jeder Befund mit Grund akzeptiert |
| R6 | Hook als Text im Bild und gesprochen (W5.6), bei Reels ohne Sprache als Text im Bild ab Sekunde 0 |
| R7 | Payoff vor dem CTA eingelöst |
| R8 | Sprecher passt zu `stimme.md`, Abschnitt 4. Jede erkennbare Person hat eine Einwilligung (W11.2), Musik ist lizenziert (W11.5) |
| R9 | Cover-Text und Caption übergeben oder als offen markiert |

Status bereit, überarbeiten oder blockiert nach `grundregeln.md`.

### Schritt 13: Speichern und liefern

**Datei:** `instagram/beitraege/JJJJ-MM-TT Reel Arbeitstitel.md` nach
`../instagram/vorlagen/beitrag.md`. Datum ist der geplante Tag aus dem Redaktionsplan. Frontmatter
mit ID, Säule, Kernkunde, Status „in Arbeit“. Gibt es die Datei schon: sagen, was sich ändert,
und erst dann ersetzen (Grundregel G7).

Abschnitt „Inhalt“ in dieser Reihenfolge:

```
### Typ und Länge
[Typ] · Ziel [X] s · ca. [Y] s bei [Tempo] Wörtern pro Minute · Sprecher: [Person aus stimme.md]

### Skript
[0:00] HOOK
Gesprochen: „…“
Im Bild: „…“
Visuell: […]
…

### Texte im Bild
| Zeit | Text im Bild | Platz |

### Beat-Sheet
[Ausgabe von beats.py oder die Schätzung von Hand, mit Befunden]

### Loop und CTA
**Loop:** [Art, ein Satz]
**CTA:** [genau einer]

### Cover
**Text:** [3 bis 5 Wörter] · **Motiv:** [ein Satz] · [von bild oder ohne bild]
```

Im Abschnitt „Hook“: gewählte Variante mit Kürzel des Musters und einem Satz Begründung,
darunter die Testvariante. Im Abschnitt „Material“: der Drehplan. Am Ende die Prüfung.

**Redaktionsplan:** Status bleibt „in Arbeit“, bis der Nutzer sagt, dass es fertig ist. Nie
selbst auf „fertig“ setzen.

**Im Chat:** höchstens zehn Zeilen.

```
REEL FERTIG ZUM DREH: [Arbeitstitel] ([ID])
Hook:      [Kürzel Name] · „[Text im Bild]“
Länge:     ca. [Y] s, [N] Beats, Ziel [X] s
Sprecher:  [Person] · [Gesicht / Stimme / ohne Sprache]
Offen:     [Platzhalter, Einwilligungen, Caption]
Datei:     instagram/beitraege/[Name].md
Prüfung:   [bereit / überarbeiten / blockiert]

Nächster Schritt: [ein Schritt, z. B. „Platzhalter füllen“ oder „drehen, dann sag ‚2612-03 ist fertig‘“]
```

## Grenzen

- Schneidet keine Videos. Das Paket endet beim Drehplan.
- Postet und plant nichts (Grundregel G1). Trial Reel und Collab richtet der Nutzer ein.
- Erfindet keine Zahlen, Ergebnisse oder Kundenfälle (G2). Kein Skript um Musik oder Ton herum,
  den der Nutzer nicht verwenden darf (W11.5).
- Ein Reel, eine Aussage. Zwei Aussagen sind zwei Reels.
