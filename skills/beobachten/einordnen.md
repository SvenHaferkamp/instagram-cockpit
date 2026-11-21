# Beobachten: Fachwissen

Wird von `SKILL.md` abschnittsweise geladen. Gemeinsames Wissen steht in
`../instagram/wissen/instagram-wissen.md` und wird hier nur mit Nummer genannt.

## 1 Accounts wählen

**Warum am eigenen Durchschnitt messen:** Hohe Zahlen allein beweisen nichts. Beispiel: Ein Account mit
200.000 Followern und 40.000 Aufrufen hatte einen gewöhnlichen Tag. Ein Account mit 3.000
Followern und 40.000 Aufrufen hat etwas gefunden, und genau das lässt sich lernen. Deshalb zählt
der Ausreißer-Faktor: Beitrag geteilt durch den Median desselben Accounts (W9).

**Größe:** höchstens etwa zehnmal so viele Follower wie der eigene Account. Was bei sehr großen
Accounts funktioniert, funktioniert oft nur wegen ihrer Größe. [Schlussfolgerung]

**6 bis 10 Accounts, gemischt:**

| Art | Anzahl | Was es ist | Wofür |
|---|---|---|---|
| direkt | 3 bis 4 | gleiche Branche, gleiches Angebot, etwas voraus | Themen, Einwände, was die eigenen Kunden dort sehen |
| benachbart | 3 bis 4 | gleicher Kernkunde, andere Branche | Formate und Hooks, bevor die eigene Branche sie hat |
| groß | 1 bis 2 | deutlich größer als die Grenze oben | nur Formate. Nie Rhythmus, Ton oder Zahlen übernehmen |

**Aus den Kaufmerkmalen ableiten** (`../instagram/wissen/kaufmerkmale.md`):

| Merkmal | Folgt für die Auswahl |
|---|---|
| M3 privat | benachbart: Accounts, denen der Kernkunde privat folgt (Familie, Gesundheit, Freizeit der Region) |
| M3 beruflich | benachbart: Anbieter, die denselben Kernkunden beruflich ansprechen (z. B. eine Steuerberaterin schaut auf Accounts für Gründer, die keine Steuerthemen haben) |
| M2 hoch | mindestens ein Account mit viel Beweis und sichtbarem Menschen. Dort lernt man Vertrauen, nicht Reichweite |
| M2 niedrig | Accounts mit direkten Angeboten und Vorher und Nachher (Recht beachten, W11.3) |
| Ort lokal | direkt: gleiche Branche in anderen Städten. Die eigene Konkurrenz vor Ort nur, wenn der Nutzer das will |
| mehrere Kernkunden | je Kernkunde mindestens ein benachbarter Account |

**Vorschlag statt Frage:** Kennt der Nutzer keine Accounts, schlägt Claude Suchwege vor: die
Suchbegriffe aus `kernkunde.md` in der Instagram-Suche, die Accounts, denen die eigenen
Lieblingskunden folgen, die eigene Sammlung gespeicherter Beiträge. Accounts erfindet Claude nie.
Der Nutzer nennt oder bestätigt jeden Handle.

## 2 Was pro Beitrag erfasst wird

| Feld | Woher |
|---|---|
| Account, Follower | Profil |
| Datum, Format, Link | Beitrag |
| Zahl | Reels: Aufrufe. Karussell und Bild: Likes. Nie mischen |
| Median des Accounts | aus denselben 12 bis 15 jüngsten Beiträgen, je Format getrennt |
| Faktor | Zahl geteilt durch Median (`../auswerten/scripts/faktor.py`) |
| Hook | erster Satz, gesprochen oder im Bild. Bei Apify nur der Anfang der Caption, der Rest kommt aus Screenshot oder Beschreibung des Nutzers |
| Länge | Sekunden oder Folienzahl |
| CTA | worum am Ende gebeten wird |

Beiträge jünger als drei Tage nicht bewerten (W1.7). Angepinnte Beiträge sind oft alt und
verzerren den Median. Liegen sie weit vor den anderen, weglassen und das sagen.

## 3 Einordnen

Nur Beiträge ab 3-fach (W9). Pro Ausreißer vier Fragen:

| Frage | Antwort in Stichworten |
|---|---|
| Format | Reel mit Gesicht, Reel ohne Gesicht, Karussell, Bild, Länge |
| Hook-Muster | Nummer und Name aus der Musterliste in `../hook/muster.md`. Ist `hook` nicht installiert: Muster in drei Wörtern beschreiben, `[ohne hook]` |
| Thema | worum es geht, in den Worten des Kernkunden |
| Was es von den normalen Beiträgen des Accounts unterscheidet | der eigentliche Fund. Typisch: anderer Hook, Gesicht statt Text, Zahl im ersten Satz, Kundenfrage, Länge, Ort |

**Was anders ist, ist wichtiger als was gut ist.** Hat ein Account immer Karussells und nur das
eine Reel mit Gesicht lief 6-fach, ist der Fund „Gesicht“, nicht „Thema X“.

**Stichprobe ehrlich nennen.** Ein Muster braucht mindestens zwei Ausreißer, am besten von
verschiedenen Accounts. Ein einzelner Ausreißer ist ein Hinweis, kein Muster. Am Ende in einem
Satz sagen, wie belastbar das Ergebnis ist: „40 Beiträge aus 7 Accounts, zwei Muster je dreimal“
trägt, „12 Beiträge aus 2 Accounts“ trägt nicht.

## 4 Übersetzen

Jeder Fund bekommt eine von drei Entscheidungen, immer mit einem Satz Grund:

| Entscheidung | Wann | Was passiert |
|---|---|---|
| übernehmen | Struktur passt zu Kernkunde, Stimme und Leitplanken, und der Nutzer hat eigenen Inhalt dafür | Idee in den Themenpool |
| testen | plausibel, aber neu für den Account oder nur einmal gesehen | Idee in den Themenpool, als 🔴 Test. Bei Reels: als Trial Reel (W10) |
| passt nicht | verstößt gegen eine Leitplanke, gegen `stimme.md` (Abschnitt 3) oder passt nicht zum Kaufrisiko | nur in `beobachtung.md`, mit Grund |

**Typische Gründe für „passt nicht“:**
- Druck und künstliche Verknappung bei hohem Kaufrisiko (M2)
- Heilversprechen oder Vorher und Nachher ohne Prüfung (W11.3)
- Ton, den `stimme.md` ausschließt
- Leistung, die der Account nicht anbietet (`kernkunde.md`, Abschnitt 3)
- Erfolg hängt an etwas, das der Nutzer nicht hat: Prominenz, Budget, Kundinnen vor der Kamera
  ohne Einwilligung (W11.2)

**Nie kopieren** (Grundregel G5, W1.6, W3.1). Übernommen werden Struktur, Format, Länge und
Hook-Muster. Wortlaut, Bilder, Ton und Schnitt bleiben beim anderen Account. Die Idee im
Themenpool beschreibt den eigenen Beitrag: eigenes Thema, eigener Beleg aus `stimme.md`
(Abschnitt 6), eigene Worte. Fehlt ein Beleg: `{{Beleg}}`.

**So sieht eine gute Zeile im Themenpool aus** (erfundenes Beispiel, Physiopraxis):

| Nr | Datum | Idee | Säule | Kernkunde | Format | Quelle | Beleg | Status |
|---|---|---|---|---|---|---|---|---|
| 14 | 2026-11-21 | Reel mit Gesicht: die Frage, die Patienten im ersten Termin am häufigsten stellen, und die ehrliche Antwort in 20 Sekunden | Wissen | Büroangestellte mit Rückenschmerzen | Reel | beobachten | Muster 2A Szene, 5,2-fach bei @…, 3,8-fach bei @… (Apify, 21.11.2026) | offen |

## 5 Vorlage zum Nachdrehen

Für einzelne Links. Ziel ist eine Anleitung, mit der der Nutzer morgen dreht, keine Analyse.

- **Was passiert:** Szenen in Reihenfolge, wer, wo, was. Nur, was in Bildern, Folien,
  Caption oder Beschreibung des Nutzers wirklich zu sehen ist. Unsicheres als
  [Schlussfolgerung].
- **Aufbau:** Hook, Mitte, Ende, mit Sekunden oder Folien, soweit bekannt.
- **Hook:** Muster aus dem Skill `hook`. Der Originalsatz nur als Blockzitat mit Account.
- **Warum es wirkt:** ein bis drei Sätze, mit Bezug auf W1 oder W5, wenn passend.
- **So sähe es bei dir aus:** eigener Inhalt aus `kernkunde.md` und `stimme.md`, eigener Hook in
  eigenen Worten, eigener CTA nach Kaufmerkmal M4. Den fertigen Hook schreibt danach der Skill
  `hook`, das Skript der Skill `reel` oder `karussell`.

Für ein Reel braucht Claude Bilder: Folienbilder aus Apify (Spalte Medien), sonst drei bis fünf
Screenshots vom Nutzer oder seine Beschreibung in ein paar Sätzen. Ein Video selbst kann Claude
ohne weitere Werkzeuge nicht ansehen. Was dann fehlt, ehrlich als Lücke nennen.
