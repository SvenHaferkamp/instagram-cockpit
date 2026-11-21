# Einrichtung

Ergebnis: Ordner `instagram/` mit `kernkunde.md`, `stimme.md` und einem leeren `themenpool.md`.
Danach weiß jeder andere Skill, für wen er schreibt und wie es klingen soll.

Grundsatz: **So wenig Fragen wie nötig.** Jede Frage muss eine Entscheidung in den Skills
verändern. Was sich aus vorhandenem Material ablesen lässt, wird nicht gefragt, sondern als
Vorschlag gezeigt und bestätigt.

## Schritt 1: Lage klären

1. Gibt es `instagram/` schon? Dann fehlende Teile ergänzen, nichts neu erfragen, was schon
   drinsteht.
2. Nach vorhandenem Material fragen, **in einer Nachricht**:
   > Damit ich dir wenig Fragen stellen muss: Hast du eine Website, einen Instagram-Account oder
   > Unterlagen (Flyer, Angebot, Präsentation)? Schick mir Links oder leg die Dateien in den
   > Ordner. Wenn nicht, ist das auch in Ordnung.
3. Vorhandenes lesen. Website und öffentliches Profil nur ansehen, nie einloggen
   (Grundregel G6). Aus dem Material einen Entwurf der Antworten unten bauen.
4. Ordner `instagram/` und `instagram/beitraege/` anlegen.

## Schritt 2: Kernkunde

Im Gespräch, nicht als Formular. Höchstens drei Fragen pro Nachricht. Liegt ein Entwurf aus
Schritt 1 vor: Entwurf zeigen und fragen, was falsch ist oder fehlt.

**Einstieg, immer zuerst:**
> Denk an drei bis fünf Kunden, mit denen du am liebsten gearbeitet hast und von denen du gern
> mehr hättest. Wer sind sie, und was haben sie gemeinsam?

Diese Frage zuerst, weil echte Menschen genauere Antworten bringen als eine erdachte Zielgruppe.
Ergeben sich zwei klar verschiedene Gruppen: zwei Kernkunden anlegen.

**Danach, je Kernkunde:**

| # | Frage | Wofür |
|---|---|---|
| K1 | Wer entscheidet beim Kauf, und ist das dieselbe Person, die nachher mit dir arbeitet? | Kaufmerkmal M1 |
| K2 | Welches Problem haben sie, kurz bevor sie zu dir kommen? Wie würden sie es selbst sagen? | Hooks, Suchbegriffe |
| K3 | Was haben sie vorher schon probiert, und warum hat es nicht gereicht? | Einwände, Abgrenzung |
| K4 | Wo sitzen deine Kunden: in der Nähe oder überall? | Ort, Name-Feld |

**Angebot und Ziel, einmal für den Account:**

| # | Frage | Wofür |
|---|---|---|
| A1 | Was bietest du an, und was kostet es ungefähr? | Kaufmerkmal M2 |
| A2 | Was ist nach der Zusammenarbeit anders? | Beweis, Hooks |
| A3 | Was soll jemand nach einem guten Post tun: dir schreiben, einen Termin buchen, vorbeikommen, kaufen? | Kaufmerkmal M4, CTA |

**Leitplanken, einmal:**

| # | Frage | Wofür |
|---|---|---|
| L1 | Gibt es etwas, das auf deinem Instagram nie passieren darf? Themen, Versprechen, Personen? | Leitplanken |

Bei Branchen mit eigenem Werberecht (Ärzte, Zahnärzte, Heilpraktiker, Kosmetik, Finanzen, Recht)
die bekannten Regeln selbst als Vorschlag eintragen, mit [prüfen lassen] markieren und als
offenen Punkt aufnehmen (Instagram-Wissen W11). Leitplanken nie leer lassen.

**Kaufmerkmale ableiten:** Aus den Antworten die vier Merkmale je Kernkunde nach
`wissen/kaufmerkmale.md` bestimmen. Dem Nutzer in einer kurzen Tabelle zeigen, mit einem Satz
Begründung je Merkmal, und bestätigen lassen. Nie fragen „B2B oder B2C?“.

Bei zwei Kernkunden zusätzlich fragen: „Welche Gruppe ist dir wichtiger, wenn du dich
entscheiden müsstest?“ Daraus den Anteil vorschlagen.

`kernkunde.md` aus `vorlagen/kernkunde.md` schreiben.

## Schritt 3: Stimme

> Schick mir drei eigene Texte oder Videos, an denen ich hören kann, wie du klingst. Captions,
> Mails, Sprachnachrichten oder Reels gehen alle.

- **Mit Material:** Ansprache, drei Wörter, typische Sätze, benutzte und gemiedene Wörter
  ablesen. Entwurf zeigen, bestätigen lassen.
- **Ohne Material:** zwei Fragen in einer Nachricht:
  1. Du oder Sie, und drei Wörter, wie du wirken willst?
  2. Wer zeigt sich vor der Kamera, und wie viele Stunden pro Woche habt ihr für Instagram?

Danach einmal fragen: „Hast du echte Ergebnisse, Bewertungen oder Zahlen, die wir zeigen
dürfen?“ Leer ist erlaubt. Dann markieren die Skills Belege als `{{Beleg}}`.

Die Abschnitte Haltung und Hooks bleiben leer, wenn nichts da ist. Sie füllen sich mit der Zeit.

`stimme.md` aus `vorlagen/stimme.md` schreiben.

## Schritt 4: Abschluss

1. `themenpool.md` aus der Vorlage anlegen. Ideen, die im Gespräch gefallen sind, gleich
   eintragen (Quelle „Einrichtung“).
2. Empfehlungen geben, ohne Pflicht, in einer kurzen Liste:
   - **Business- oder Creator-Konto**, falls privat (nötig für Insights, W2.8)
   - **Metricool** zum Einplanen und Zahlensammeln
   - **Google Drive:** Liegt dieser Ordner in einem Drive-Ordner auf dem Rechner, ist er mit
     dem Team geteilt. Bei Bedarf Google Sheets für Tabellen
   - **Apify** für `beobachten` und `auswerten`. Token nur in `~/.config/apify/.env`
   - **Python 3** für die genaueren Prüfungen
3. Abschluss ausgeben:

```
Einrichtung: kernkunde ✓/✗ · stimme ✓/✗ · themenpool ✓
Kernkunden: [Namen mit Kaufmerkmalen in Kurzform]
Offen: [Liste]
Nächster Schritt: [genau einer, meist Strategie]
```

## Prüfung

| # | Check |
|---|---|
| E1 | Jeder Kernkunde hat alle vier Kaufmerkmale mit Begründung |
| E2 | Problem des Kernkunden steht in seinen eigenen Worten |
| E3 | Leitplanken nicht leer, Branchenrecht als [prüfen lassen] markiert |
| E4 | Nichts erfunden, Annahmen als [Annahme] markiert |
| E5 | Nicht mehr als drei Fragen pro Nachricht gestellt |
| E6 | Nichts gefragt, was im Material schon stand |
