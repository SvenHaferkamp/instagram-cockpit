---
name: Instagram-Cockpit
description: Ruhiger Arbeitsplatz für einen Instagram-Kreislauf in sieben Stationen, mit genau einem großen nächsten Schritt.
colors:
  accent: "#8c3b5e"
  accent-hover: "#763150"
  accent-soft: "#f4e7ee"
  on-accent: "#ffffff"
  bg: "#faf9fa"
  surface: "#ffffff"
  side: "#f5f0f3"
  fg: "#1d1a1c"
  muted: "#6a6268"
  line: "#e7e0e4"
  line-strong: "#d6ccd2"
  idle-bg: "#efeaed"
  ok: "#1f7a4d"
  ok-bg: "#e3f2e9"
  warn: "#885a00"
  warn-bg: "#fbf0d8"
  bad: "#b3261e"
  bad-bg: "#fbe5e3"
  accent-dark: "#d98fb1"
  accent-hover-dark: "#e6a8c4"
  accent-soft-dark: "#3a2430"
  on-accent-dark: "#1d1a1c"
  bg-dark: "#151214"
  surface-dark: "#1e1a1d"
  side-dark: "#1a1619"
  fg-dark: "#f0eaed"
  muted-dark: "#aa9fa6"
  line-dark: "#322b30"
  line-strong-dark: "#453b42"
  idle-bg-dark: "#2a2428"
  ok-dark: "#73d3a1"
  ok-bg-dark: "#163126"
  warn-dark: "#f0c56e"
  warn-bg-dark: "#382c15"
  bad-dark: "#ff8f86"
  bad-bg-dark: "#3b1d1b"
typography:
  display:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "2.1rem"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1.5
  meta:
    fontFamily: "Inter, Segoe UI, system-ui, -apple-system, sans-serif"
    fontSize: "12.5px"
    fontWeight: 400
    lineHeight: 1.35
rounded:
  focus: "6px"
  item: "7px"
  control: "8px"
  button: "9px"
  card: "10px"
  card-lg: "14px"
  pill: "999px"
spacing:
  2xs: "4px"
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "20px"
  xl: "28px"
  2xl: "40px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.button}"
    padding: "11px 18px"
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
  button-quiet:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.fg}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.button}"
    padding: "9px 14px"
  button-quiet-hover:
    backgroundColor: "{colors.idle-bg}"
  chip-status:
    backgroundColor: "{colors.accent-soft}"
    textColor: "{colors.accent}"
    rounded: "{rounded.pill}"
    padding: "3px 9px"
  nav-item:
    textColor: "{colors.fg}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.item}"
    padding: "7px 10px"
  nav-item-current:
    backgroundColor: "{colors.surface}"
  segmented:
    backgroundColor: "{colors.idle-bg}"
    rounded: "{rounded.control}"
    padding: "3px"
  segmented-option-pressed:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.fg}"
    rounded: "{rounded.focus}"
    padding: "5px 10px"
  card-next:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card-lg}"
    padding: "28px 30px"
  card-group:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "14px"
  banner-bad:
    backgroundColor: "{colors.bad-bg}"
    textColor: "{colors.fg}"
    rounded: "{rounded.card}"
    padding: "14px 16px"
---

# Design System: Instagram-Cockpit

## Overview

**Creative North Star: "Der aufgeräumte Schreibtisch"**

Das Cockpit spielt den Kategorie-Standard von Arbeitswerkzeugen wie Notion oder Metricool ehrlich: helle, leicht getönte Seitenleiste links, fast weiße Arbeitsfläche rechts, eine einzige Schrift, ruhige Linien statt Kacheln. Auf dieser Fläche liegt genau ein Gegenstand obenauf: die Karte „Nächster Schritt“ mit großer Überschrift und einem Hauptknopf. Alles andere (Kreislauf, Team, Konnektoren) steht als Stand daneben und darunter, nicht als Kennzahl.

Die Dichte ist mittel: genug Luft, dass eine Marketing-Mitarbeiterin ohne Erklärung in Sekunden sieht, was jetzt dran ist; genug Information, dass sie den Kreislauf von Marke bis Rückblick als Ganzes erkennt. Das System wirkt weder technisch (keine Zahlenwände, keine Fortschrittsbalken, kein Entwickler-Look) noch verspielt (keine Gamification, kein Konfetti, keine Emojis). Das dunkle Thema ist gleichwertig, nicht nachgereicht.

Die Akzentfarbe gehört dem Mandanten. Im Muster steht ein gedecktes Beere-Violett als Beispiel; beim Einrichten ersetzt die Markenfarbe des Kunden genau diesen Platz, und alle abgeleiteten Töne (Hover, Soft, On-Accent, Dunkelvariante) werden mit ersetzt.

**Key Characteristics:**
- Ein nächster Schritt, groß und oben; alles andere ist Stand.
- Inter als einzige Schrift, Hierarchie über Größe und Gewicht.
- Akzent nur für Hauptaktion, Auswahl und den aktuellen Schritt.
- Zustandsfarben grün, bernstein, rot nur mit Bedeutung.
- Flach mit einem einzigen weichen Schatten für „liegt obenauf“.
- Helles und dunkles Thema gleichwertig über dieselben Tokens.

## Colors

Warm getönte Neutraltöne mit einem Hauch Akzent, eine Mandanten-Akzentfarbe und drei Zustandsfarben mit eigener Hintergrundstufe.

### Primary
- **Mandanten-Akzent** (accent, im Muster Beere-Violett): Hauptknopf, aktueller Schritt im Kreislauf (Ring und Punkt), ausgewählte Station, hervorgehobene Teamgruppe, Fokusring, Caret, Formular-accent-color. Platzhalter für die Markenfarbe des Mandanten; Kontrast zu on-accent muss beim Tausch geprüft werden.
- **Akzent gedrückt** (accent-hover): Hover des Hauptknopfs, etwas tiefer im hellen Thema, etwas heller im dunklen.
- **Akzent-Hauch** (accent-soft): Hintergrund des Status-Chips, Halo um den aktuellen Schritt, Textauswahl.
- **Auf Akzent** (on-accent): Schrift und Icons auf Akzentflächen; weiß im hellen, fast schwarz im dunklen Thema.

### Neutral
- **Papier** (bg): Arbeitsfläche, fast weiß mit minimalem Rosé-Stich.
- **Blatt** (surface): Karten, aktiver Navigationseintrag, gedrückte Segmente, Stationen beim Hover.
- **Seitenleiste** (side): leicht in den Akzent getönte Navigationsfläche; gemischt mit surface (55 %) auch die rechte Spalte der Karte „Nächster Schritt“.
- **Tinte** (fg): Fließtext und Überschriften.
- **Bleistift** (muted): Metadaten, Stationsstatus, Abschnittsuntertitel, Gruppentitel.
- **Haarlinie** (line) und **Kante** (line-strong): Trennlinien und Kartenränder; line-strong für Knopfränder, leere Ringe und Scrollbalken.
- **Ruhefläche** (idle-bg): Hover-Hintergrund für Navigation und Helfer, Schiene des Segmentschalters.

### Zustand
- **Erledigt** (ok / ok-bg), **Achtung** (warn / warn-bg), **Gesperrt** (bad / bad-bg): nur für echte Zustände eines Schritts oder Konnektors (erledigt, bereit/wartend auf Aktion, gesperrt/fehlt).

### Named Rules
**The Mandanten-Slot Rule.** Der Akzent ist ein Platzhalter, keine Hausfarbe. Neue Flächen referenzieren immer `--accent` und seine Ableitungen, nie den Beispielwert direkt.

**The Drei-Orte Rule.** Der Akzent erscheint nur an drei Orten: Hauptaktion, Auswahl, aktueller Schritt. Ein zweiter akzentgefüllter Knopf auf derselben Ansicht ist ein Fehler.

**The Bedeutung-zuerst Rule.** Grün, Bernstein und Rot tragen ausschließlich Zustand. Nie als Dekor, nie als Säulen- oder Kategoriefarbe.

## Typography

**Display Font:** Inter (mit Segoe UI, system-ui, -apple-system, sans-serif)
**Body Font:** Inter
**Label/Mono Font:** keine eigene; Zahlen in Listen und Ringen laufen mit tabellarischen Ziffern.

**Character:** Eine neutrale, gut lesbare Werkzeugschrift; Ordnung entsteht allein über Größe, Gewicht (400, 500, 600, 700) und leicht negative Laufweite in Überschriften.

### Hierarchy
- **Display** (700, 2.1rem, 1.15, -0.02em): nur die Überschrift der Karte „Nächster Schritt“. Auf Telefonbreite 1.4rem.
- **Headline** (600, 1.25rem): Begrüßung oben auf der Arbeitsfläche.
- **Title** (700, 1.15rem): Abschnittsköpfe wie „Kreislauf“ und „Dein Team“.
- **Body** (400, 15px, 1.5): Grundtext; der Einleitungssatz der Hauptkarte in muted, maximal 60ch.
- **Body-sm** (14px): Navigation, Knöpfe (14 bis 14.5px, 500 bis 600), Helfer- und Stationsnamen.
- **Label** (600, 12 bis 13px, muted): Gruppentitel, Navigationsrubriken, „Danach im Kreislauf“, Chip-Text. Satzschreibung, keine Versalien.
- **Meta** (400, 12.5px, muted): Status unter Stationen, Beschreibungen der Helfer, Fußzeile, dt-Bezeichner.

### Named Rules
**The Eine-Schrift Rule.** Inter ist die einzige Schrift. Keine zweite Display-Schrift, keine Monospace für Zahlen; tabellarische Ziffern reichen.

**The Satzschreibung Rule.** Rubriken und Labels stehen in normaler Satzschreibung in muted und 600, nie in gesperrten Versalien.

## Layout

Zweispaltiges Raster: feste Seitenleiste (260px, sticky, volle Höhe) und eine Arbeitsfläche mit maximal 1180px Breite, Innenabstand 28px oben, 40px unten und mindestens 32px seitlich (Safe-Area beachtet). Die Arbeitsfläche ist ein vertikaler Stapel mit 28px Abstand: Kopf (Begrüßung links, Musterschalter rechts), optionales Banner, Karte „Nächster Schritt“, Kreislauf, Team, Fußzeile.

Die Hauptkarte teilt sich in Hauptteil und eine 300px breite Spalte „Danach im Kreislauf“. Der Kreislauf ist eine waagerechte Reihe aus sieben gleich breiten Stationen auf einer durchgehenden Haarlinie, mit gestricheltem Rückpfeil von Rückblick zu Themen darunter. Das Team steht in vier Spalten.

Responsive: Unter 1100px rutscht „Danach“ unter den Hauptteil, das Team geht auf zwei Spalten. Unter 860px wird die Seitenleiste zur Kopfzeile ohne Navigation, Konnektoren erscheinen als Kurzzeile unter dem Datum, der Kreislauf wird zur senkrechten Liste mit Linie links, der Rückpfeil entfällt, Team einspaltig, Seitenrand 16px.

Spacing-Rhythmus: 4, 8, 12, 16, 20, 28, 40px; dazwischen 6, 10 und 14px für Feinabstände in dichten Bauteilen.

## Elevation & Depth

Überwiegend flach mit Tonstufen: Papier, Seitenleiste und Blatt unterscheiden sich über Helligkeit und Haarlinien. Ein einziger weicher, zweistufiger Schatten markiert, was „obenauf liegt“: die Hauptkarte, der aktive Navigationseintrag, das gedrückte Segment, die ausgewählte Station, die hervorgehobene Teamgruppe, der Toast.

### Shadow Vocabulary
- **Obenauf** (`box-shadow: 0 1px 2px rgba(40,20,30,.05), 0 4px 14px rgba(40,20,30,.05)`; dunkel `0 1px 2px rgba(0,0,0,.3), 0 4px 14px rgba(0,0,0,.25)`): Auswahl und die eine Hauptkarte.
- **Halo** (`box-shadow: 0 0 0 3px` bzw. `4px var(--accent-soft)`): nur um den aktuellen Schritt (Punkt in der Navigation, Ring im Kreislauf).

### Named Rules
**The Ein-Schatten Rule.** Es gibt genau einen Schatten. Er bedeutet „ausgewählt oder obenauf“, nie Dekor. Teamkarten ruhen flach mit Haarlinie und bekommen ihn nur bei Hervorhebung.

## Shapes

Sanft gerundet, nie pillenförmig außer beim Chip und runden Status-Markern. Radien steigen mit der Größe: Fokusring und Segmente 6px, Listeneinträge 7px, Schalter und Monogramm 8px, Knöpfe 9px, Karten, Stationen und Banner 10px, die Hauptkarte 14px. Kreise (Ringe 32px, Nummern 22px, Punkte 8px) tragen Zustand und Reihenfolge. Ränder sind 1px Haarlinien; leere Ringe 2px in line-strong. Icons sind feine Strichzeichnungen (16px, Strichstärke 1.6 bis 1.8) in currentColor.

## Components

### Buttons
Klar und erwachsen, ein Hauptknopf pro Ansicht.
- **Shape:** sanft gerundet (9px).
- **Primary:** Akzentfläche, on-accent Schrift, 600, 14.5px, Innenabstand 11px 18px, optional Pfeil-Icon rechts.
- **Hover / Focus:** Hover auf accent-hover; Fokus 2px Akzent-Outline mit 2px Abstand. Deaktiviert mit 50 % Deckkraft.
- **Quiet:** Blatt mit 1px line-strong Rand, 500, 14px, 9px 14px; Hover auf idle-bg. Für Nebenaktionen wie „Später erinnern“ oder „Erneut prüfen“.

### Chips
- **Style:** Pille in accent-soft mit Akzentschrift, 12px, 600, 3px 9px. Steht neben der Display-Überschrift und nennt den Zustand des Schritts („Jetzt dran“, „2 Posts offen“).
- **State:** nur eine Variante; Zustandsfarben laufen über Punkte und Ringe, nicht über Chips.

### Cards / Containers
- **Corner Style:** 14px für die Hauptkarte, 10px für Teamgruppen und Banner.
- **Background:** surface; die Nebenspalte der Hauptkarte in einer Mischung aus side und surface.
- **Shadow Strategy:** nur die Hauptkarte ruht mit dem Obenauf-Schatten; Gruppen bekommen ihn bei Hervorhebung zusammen mit Akzentrand.
- **Border:** 1px line.
- **Internal Padding:** Hauptkarte 28px 30px (Telefon 20px), Nebenspalte 28px 24px, Gruppen 14px.

### Navigation
- **Style:** Seitenleiste in side, Einträge 14px mit Nummer in muted, Name, Status rechts in 12px muted und Zustandspunkt.
- **States:** Hover idle-bg; aktueller Eintrag als Blatt mit Obenauf-Schatten und 600. Rubriken („Kreislauf“, „Konto“) als Label.
- **Mobile:** Navigation und Konnektorliste entfallen; Monogramm und Titel bleiben als Kopf.

### Segmentschalter
Schiene in idle-bg (8px, 3px Innenabstand), Optionen 12.5px 500 in muted; die gedrückte Option als Blatt mit fg-Schrift und Obenauf-Schatten. Auf Telefonbreite füllt er die Zeile.

### Kreislauf-Station (Signatur)
Knopf mit Ring (32px), Name (14px, fett) und Status (12.5px muted), auf einer gemeinsamen Haarlinie. Ring-Zustände: erledigt als grüne Fläche mit Haken, aktuell als Akzentfläche mit Halo, Achtung und gesperrt als farbiger Rand mit Nummer, wartend als leerer Ring mit Nummer. Hover zeigt Blatt mit Haarlinie, Auswahl Blatt mit Akzentrand und Schatten. Der gestrichelte Rückpfeil in muted verbindet Rückblick und Themen.

### Zustandspunkt
8px Kreis: line-strong für wartend, ok, warn, bad, Akzent mit Halo für den aktuellen Schritt. Wiederkehrend in Navigation und Konnektorliste.

### Banner
Hinweis bei fehlendem Konnektor: bad-bg Fläche, 1px Rand aus 35 % bad, Warn-Icon in bad, fetter Titel, ein Satz mit dem Weg zur Lösung, Quiet-Knopf rechts. Keine Sackgasse: der Text sagt immer, was zu tun ist.

### Toast
Unten mittig, invertiert (fg-Fläche, bg-Schrift), 9px Radius, gleitet in 0.2s ease-out ein. Bestätigt Klicks auf noch nicht gebaute Teile ruhig statt mit Fehlermeldung.

## Do's and Don'ts

### Do:
- **Do** genau einen Hauptknopf in der Akzentfarbe pro Ansicht setzen, alles andere als Quiet-Knopf.
- **Do** jede neue Farbfläche über die Tokens (`--accent`, `--accent-soft`, `--surface` …) bauen, damit Mandantenfarbe und dunkles Thema ohne Nacharbeit greifen.
- **Do** Zustand über Punkt, Ring und Wort zeigen („freigegeben“, „1 von 3 fertig“, „gesperrt“), nicht über Prozent oder Balken.
- **Do** Noch nicht Gebautes ruhig als „kommt später“ in muted und mit normalem Cursor zeigen.
- **Do** Bewegung kurz und weich halten (0.2s ease-out für Zustände, 0.22s cubic-bezier(.16,1,.3,1) für das Setzen der Hauptkarte) und bei reduzierter Bewegung abschalten.

### Don't:
- **Don't** Kennzahl-Kacheln, Fortschrittsbalken oder Diagramme auf den Startbildschirm setzen.
- **Don't** den Beispielakzent als feste Hausfarbe verwenden oder hart in Komponenten schreiben.
- **Don't** Grün, Bernstein oder Rot dekorativ einsetzen.
- **Don't** eine zweite Schrift, Versal-Rubriken über Überschriften oder Emojis einführen.
- **Don't** Schatten zur Dekoration nutzen; er bedeutet ausschließlich obenauf oder ausgewählt.
