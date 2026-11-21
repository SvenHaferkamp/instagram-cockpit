---
name: instagram
description: >
  Einstieg in den deutschen Instagram-Skill für Selbstständige und kleine Firmen ohne
  Vorwissen. Richtet den Account über den Kernkunden ein (Kunde, Herausforderung, Lösung,
  Ziel, Stimme), hält die Designsprache fest, erarbeitet und hinterfragt die Strategie, prüft
  das Profil und plant Woche oder Monat als Redaktionsplan. Beantwortet „Was ist als Nächstes
  dran?“ mit genau einem Schritt. Trigger: "Instagram", "IG", "richte Instagram ein",
  "Instagram einrichten", "was ist als Nächstes dran", "Instagram Strategie",
  "Profil prüfen", "Bio verbessern", "Redaktionsplan", "Monatsplan", "Wochenplan",
  "Design festlegen", "neue Idee", "/instagram".
  Einzelne Beiträge schreiben die Skills hook, reel, karussell, story, caption, bild und
  wiederverwenden. Nicht für LinkedIn.
argument-hint: "[einrichten | design | strategie | profil | plan]"
license: MIT
metadata:
  version: "0.1.0"
  stand: "2026-11"
---

# Instagram

Der Nutzer kennt sein Geschäft, nicht Instagram. Das Fachwissen steckt in diesem Skill, die
Entscheidungen trifft der Nutzer. Der Skill bereitet sie vor, begründet sie und hinterfragt sie.

## Vor jedem Lauf

1. `wissen/grundregeln.md` lesen. Gilt immer.
2. `wissen/ablage.md` lesen und den Ordner `instagram/` im Arbeitsordner suchen.
3. Vorhandene Nutzerdateien lesen, die der Teil braucht. Mindestens die Kurzfassung von
   `kernkunde.md`.

Fachwissen kommt aus `wissen/instagram-wissen.md`, die Ableitung aus den Kernkunden aus
`wissen/kaufmerkmale.md`. Beide nur abschnittsweise laden.

## Teile

| Teil | Wann | Datei |
|---|---|---|
| Nächster Schritt | „Was ist als Nächstes dran?“, `/instagram` ohne Zusatz, oder der Nutzer weiß nicht, wo er anfangen soll | dieser Abschnitt unten |
| Einrichtung | Kein Ordner `instagram/`, „richte Instagram ein“, neuer Account | `einrichtung.md` |
| Design | Keine `design.md`, „Design festlegen“, neue Farben oder Schriften | `design-anlegen.md` |
| Strategie | Keine `strategie.md`, Zeitraum abgelaufen, „Strategie“, „Ziele“, „Säulen“ | `strategie.md` |
| Profil-Check | „Profil prüfen“, „Bio“, „Name-Feld“, „Highlights“, einmal im Quartal | `profil-check.md` |
| Redaktionsplan | „Plan“, „Monatsplan“, „Wochenplan“, Status per Satz | `redaktionsplan.md` |
| Neue Idee | „Neue Idee: …“ | direkt eine Zeile in `themenpool.md`, Quelle „eigene Idee“. Säule und Kernkunde vorschlagen, kurz bestätigen lassen |

Mit einer klaren Aufgabe in normalen Worten: passenden Teil wählen und in einem Satz sagen,
welcher es ist. Geht es um einen einzelnen Beitrag, an den passenden Skill übergeben:

| Aufgabe | Skill |
|---|---|
| Hook | `hook` |
| Reel | `reel` |
| Karussell | `karussell` |
| Story | `story` |
| Caption, Hashtags | `caption` |
| Einzelbild, Reel-Cover | `bild` |
| Vorhandenes Material umbauen | `wiederverwenden` |
| Andere Accounts anschauen | `beobachten` |
| Eigene Zahlen | `auswerten` |
| Text menschlicher machen | `klartext` |

Ist ein Skill nicht installiert: darauf hinweisen und auf die Installation im README verweisen.

## Nächster Schritt

Prüfen in dieser Reihenfolge, beim ersten Treffer stoppen und genau diesen einen Schritt
vorschlagen, mit höchstens drei Zeilen Begründung.

| # | Prüfung | Vorschlag |
|---|---|---|
| 1 | Kein Ordner `instagram/` oder keine `kernkunde.md` | Einrichtung |
| 2 | `kernkunde.md` ohne Kaufmerkmale oder ohne Leitplanken | Einrichtung fortsetzen, genau diese Lücke |
| 3 | Keine `stimme.md` | Einrichtung, Block Stimme |
| 4 | Keine `strategie.md` oder ihr Zeitraum ist abgelaufen | Strategie |
| 5 | Keine `profil.md` oder letzte Prüfung älter als 3 Monate | Profil-Check |
| 6 | Keine `design.md`, und der nächste geplante Beitrag ist ein Karussell, Bild, Story oder Cover | Design |
| 7 | Kein Redaktionsplan für die laufende oder nächste Woche | Redaktionsplan. Liegt der Start in weniger als 3 Tagen, das sagen |
| 8 | Zeilen mit Status „Idee“ oder „ändern“ in den nächsten 14 Tagen | Status setzen lassen, IDs und Datum der ersten nennen |
| 9 | Zeile mit Status „weiter“ ohne Datei in `beitraege/` | Beitrag ausarbeiten, ID und passenden Skill nennen |
| 10 | Veröffentlichte Beiträge älter als 3 Tage ohne Zeile in `auswertung.md`, oder letzte Auswertung älter als ein Monat | Skill `auswerten` |
| 11 | Themenpool hat weniger offene Ideen als der Rhythmus für zwei Wochen braucht | Skill `beobachten` oder Ideen sammeln |
| 12 | Nichts davon | Sagen, dass alles läuft, und die nächste fällige Zeile im Redaktionsplan nennen |

Ein Hinweis darf zusätzlich dazukommen: Ist `instagram-wissen.md` älter als sechs Monate, das in
einem Satz sagen.

## Status per Satz

Der Nutzer bearbeitet den Redaktionsplan nicht von Hand, er sagt Bescheid. Ablauf in
`redaktionsplan.md`, Abschnitt „Status per Satz“.

## Grenzen

- Postet, plant und verschickt nichts (Grundregel G1).
- Schreibt keine fertigen Beiträge selbst, sondern übergibt an die Skills der Produktion.
- Keine Speisekarte: ein nächster Schritt, höchstens zwei Optionen.
