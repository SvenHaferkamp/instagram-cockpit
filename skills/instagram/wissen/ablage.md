# Ablage

Wo die Dateien des Nutzers liegen und wie sie aufgebaut sind. Alle Skills lesen hier nach,
bevor sie eine Nutzerdatei lesen oder schreiben. Ändert sich die Ablage (z. B. später Google
Sheets), ändert sich nur diese Datei.

## Ort

Alle Nutzerdateien liegen im Arbeitsordner unter `instagram/`. Ein Arbeitsordner gehört zu genau
einem Instagram-Account. Wer mehrere Accounts betreut, legt mehrere Arbeitsordner an.

**Suchen:**
1. `instagram/` im aktuellen Arbeitsordner
2. Nennt der Nutzer einen anderen Pfad, gilt dieser für die Sitzung
3. Nichts gefunden: Skill `instagram` mit der Einrichtung vorschlagen. Ohne Einrichtung nur auf
   ausdrücklichen Wunsch arbeiten und jede Annahme mit [Annahme] markieren

Nie Nutzerdateien in einen Skill-Ordner schreiben.

## Dateien

| Datei | Inhalt | Legt an | Vorlage |
|---|---|---|---|
| `kernkunde.md` | Account, Kernkunden mit Kaufmerkmalen, Angebot, Ziel, Leitplanken | Einrichtung | `vorlagen/kernkunde.md` |
| `stimme.md` | Wie der Account klingt, wer sich zeigt, Beweise | Einrichtung | `vorlagen/stimme.md` |
| `design.md` | Farben, Schriften, Logo, Bildstil, Formate, Safe Zones | Design | `vorlagen/design.md` |
| `strategie.md` | Ziele, Säulen, Format-Mix, Rhythmus, Lernprotokoll | Strategie | `vorlagen/strategie.md` |
| `profil.md` | Stand des Profils, Bewertung, Verlauf | Profil-Check | `vorlagen/profil.md` |
| `redaktionsplan.md` | Geplante Beiträge | Redaktionsplan | `vorlagen/redaktionsplan.md` |
| `themenpool.md` | Alle Ideen, aus denen geplant wird | Einrichtung (leer) | `vorlagen/themenpool.md` |
| `auswertung.md` | Zahlen der eigenen Beiträge und Erkenntnisse | auswerten | `vorlagen/auswertung.md` |
| `beobachtung.md` | Beobachtete Accounts, Ausreißer mit Faktor, Vorlagen zum Nachdrehen | beobachten | `vorlagen/beobachtung.md` |
| `beitraege/` | Ein fertiger Beitrag pro Datei | Produktions-Skills | `vorlagen/beitrag.md` |
| `material/` | Optional: Fotos, Videos, Logo, Schriften des Nutzers | Nutzer | keine |

Die Vorlagen liegen im Skill `instagram` unter `vorlagen/`.

## Feste Spalten

Diese Spaltennamen ändern sich nicht. Spalten nur ergänzen, nie umbenennen oder umsortieren.

**redaktionsplan.md**

| ID | Datum | Format | Säule | Kernkunde | Arbeitstitel | CTA | Status | Datei | Notiz |
|---|---|---|---|---|---|---|---|---|---|

- **ID:** `JJMM-NN`, z. B. `2612-03`. Nach Datum vergeben, nie neu vergeben
- **Format:** Reel, Karussell, Bild, Story
- **Status:** Idee · weiter · ändern · verworfen · in Arbeit · fertig · veröffentlicht
- **Datei:** Pfad in `beitraege/`, sobald der Beitrag entsteht

**themenpool.md**

| Nr | Datum | Idee | Säule | Kernkunde | Format | Quelle | Beleg | Status |
|---|---|---|---|---|---|---|---|---|

- **Nr:** fortlaufend, nie neu vergeben
- **Quelle:** eigene Idee · Kundenfrage · Einrichtung · Redaktionsplan · Profil-Check · beobachten · auswerten · wiederverwenden
- **Beleg:** warum die Idee trägt, z. B. „Ausreißer 4,2-fach bei @…“ oder „kam dreimal im Gespräch“
- **Status:** offen · eingeplant → ID · verworfen: Grund

**auswertung.md**

| ID | Datum | Format | Säule | Hook-Muster | Reichweite | Faktor | Sends | Saves | Kommentare | Profilbesuche | Anfragen | Quelle | Erkenntnis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- **Hook-Muster:** Kürzel aus `../hook/muster.md` (1A bis 5D)
- **Reichweite:** nur aus Insights oder Export. Liefert die Quelle nur Aufrufe (z. B. Apify),
  bleibt Reichweite leer, der Faktor wird auf die Aufrufe gerechnet und in „Quelle“ vermerkt:
  „Apify TT.MM.JJJJ, Faktor auf Aufrufe“
- **Faktor:** Reichweite geteilt durch den Median des Accounts im Zeitraum (Instagram-Wissen W9)
- **Quelle:** Insights · Screenshot · Apify · Metricool, mit Abrufdatum

## Dateinamen in `beitraege/`

`JJJJ-MM-TT Format Arbeitstitel.md`, z. B. `2026-12-03 Reel Drei Fehler beim Erstgespräch.md`.
Datum ist der geplante Veröffentlichungstag. Die ID aus dem Redaktionsplan steht in der Datei.

Stories haben keine ID. Im Frontmatter steht `id: Story KW NN`. Im Redaktionsplan steht der
Dateiname in Klammern hinter dem Story-Stichwort.

## Bilder und Videos

Der Skill legt Dateien von Bildern und Videos nur dort ab, wo der Nutzer es sagt. Standard:
`instagram/material/`. Originale nie verändern, Bearbeitungen als Kopie.
