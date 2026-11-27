# Floskeln und KI-Muster im Deutschen

Gesammelt aus deutschen Captions, Reels, Karussells und Profilen. Nicht aus dem Englischen
übersetzt: Deutsche KI-Texte haben eigene Muster, etwa den Nominalstil, „auf Augenhöhe“ oder das
gehäufte „Nicht X, sondern Y“.

Diese Datei erklärt die Muster. Den Teil, den eine Maschine zählen kann, enthält
`scripts/floskeln.json`. Was nur beim Lesen auffällt, steht hier mit „nur lesen“.

## Prinzip

1. **Dichte zählt.** Ein einzelnes Wort ist kein Fehler. „Nachhaltig“ in einem Satz über
   Holzfenster ist Deutsch. „Nachhaltig“, „ganzheitlich“ und „Mehrwert“ im selben Absatz sind
   eine Handschrift. Gezählt wird pro Absatz, bei Karussells pro Folie:

   | Treffer im Absatz | Folge |
   |---|---|
   | 1 | bleibt |
   | 2 | Grenzfall, melden, meist eins ersetzen |
   | 3 und mehr | Absatz neu schreiben, nicht Wort für Wort tauschen |

   Über den ganzen Text: ab 3 Floskeln pro 100 Wörter ein Hinweis, ab 5 überarbeiten. Richtwert
   [Schlussfolgerung], abgeleitet aus der Absatzregel.
2. **Manche Muster fallen beim ersten Mal auf.** Enthüllungsfragen, aufgesetzte Ehrlichkeit,
   Floskel-Opener, generische CTAs, Reste aus dem KI-Werkzeug und Gedankenstriche. Die stehen in
   `floskeln.json` unter `sofort`.
3. **Die Stimme geht vor.** Was in `stimme.md` unter „Wörter, die wir wirklich benutzen“ steht,
   ist für diesen Account nie eine Floskel. Steht ein Muster in einem echten Satz unter „Klingt
   nach uns“, gehört es zur Stimme. Was unter „Nie gesagt“ steht, fliegt immer raus.
4. **Kein Tausch innerhalb der Liste.** „Nachhaltig“ durch „zukunftsfähig“ ersetzen ist kein
   Ersatz. Meist hilft Streichen oder das Konkrete nennen.
5. **Konkretes nicht erfinden.** Fehlt die Zahl, das Beispiel oder der Name, fragt klartext
   danach (Grundregel G2).
6. **Verhältnismäßig bleiben.** Ein sauberer Text bekommt zwei oder drei Eingriffe, keine Quote.
   Im Zweifel bleibt der Satz, wie er ist.

## 1 Floskel-Wörter (zählen nach Dichte)

Die vollständige Liste mit Mustern steht in `scripts/floskeln.json`. Hier die Gruppen mit
Beispielen.

| Gruppe | Wörter | Beispiel | Warum es auffällt | So geht es besser |
|---|---|---|---|---|
| Wertwörter ohne Inhalt | nachhaltig, ganzheitlich, Mehrwert, wertvoll, optimal, individuell, maßgeschneidert | „Wir bieten dir ganzheitliche Beratung mit echtem Mehrwert.“ | Behauptet Qualität, ohne sie zu zeigen. Passt auf jede Branche | Sagen, was der Kunde bekommt: „Wir schauen uns Belege, Verträge und Rücklagen in einem Termin an.“ |
| Beraterdeutsch | Synergien, Potenzial, Transformation, Mindset, Win-win, Expertise, innovativ | „So entfaltest du dein volles Potenzial.“ | Klingt nach Folie im Konferenzraum, nicht nach Mensch | Was konkret möglich wird: „So schaffst du die Steuererklärung an einem Wochenende.“ |
| Haltungswörter | auf Augenhöhe, authentisch, mit Leidenschaft, Wertschätzung | „Wir begegnen dir auf Augenhöhe.“ | Wer es sagen muss, zeigt es nicht. Steht auf fast jeder Praxisseite | Beschreiben, wie es abläuft: „Du sitzt mit am Bildschirm und siehst jede Zahl.“ |
| Bewertung „spannend“ | spannend | „Ein spannendes Thema!“ | Bewertet, statt zu sagen, was überrascht | Die Überraschung selbst: „Die Hälfte unserer Patienten trainiert zu viel, nicht zu wenig.“ |
| Bildsprache aus dem Baukasten | eintauchen, Reise, Schlüssel zu, Herzstück, Dreh- und Angelpunkt, in der Welt von, digitale Landschaft, nächstes Level | „Tauch mit mir ein in die Welt der Ernährung.“ | Bilder, die niemand sieht. Typischer Einstieg generierter Texte | Direkt anfangen: „Drei Dinge, die ich jeden Morgen esse, und warum.“ |
| Verben aus dem Bericht | beleuchten, unterstreichen, befähigen, navigieren, revolutionieren, ermöglichen | „In diesem Beitrag beleuchten wir die Hintergründe.“ | Schriftsprache, die beim Sprechen niemand nutzt | „Ich erkläre dir, warum …“ |
| Abholen und mitnehmen | abholen, an die Hand geben, gemeinsam wachsen, Herausforderungen meistern | „Ich hole dich da ab, wo du stehst.“ | Coaching-Formel, sagt nichts über den Ort | Den Ort nennen: „Du hast seit drei Monaten keine Rechnung geschrieben? Dann fangen wir dort an.“ |
| Verstärker | entscheidend, essenziell, maßgeblich, elementar, definitiv, zweifellos, kraftvoll, bahnbrechend | „Das ist ein entscheidender Faktor.“ | Ersetzt die Begründung durch Lautstärke | Weglassen oder begründen |
| Füllwörter | letztendlich, grundsätzlich, im Grunde genommen, heutzutage | „Letztendlich geht es grundsätzlich darum …“ | Polster ohne Aussage | Streichen |
| Überleitungen | darüber hinaus, des Weiteren, zudem, nicht zuletzt, es ist wichtig, zu | „Darüber hinaus ist es wichtig, zu beachten …“ | Aufsatzsprache. Auf Instagram trägt der Zeilenumbruch die Gliederung | Neuer Satz, neue Zeile, ohne Überleitung |

## 2 Opener und Schlusssätze (sofort)

| Muster | Beispiel | Warum es auffällt | So geht es besser |
|---|---|---|---|
| Zeitgeist-Opener | „In der heutigen schnelllebigen Welt …“, „Gerade in Zeiten wie diesen …“, „Heutzutage …“ | Der häufigste Einstieg generierter Texte. Kostet die wichtigsten Wörter vor der Feed-Kante (Instagram-Wissen W5.2) | Mit dem Punkt anfangen: „Für den Einspruch gegen deinen Steuerbescheid hast du einen Monat.“ |
| Kein Geheimnis | „Es ist kein Geheimnis, dass …“ | Kündigt an, dass gleich etwas Bekanntes kommt | Streichen, die Aussage bleibt |
| Wir alle | „Wir alle kennen das …“ | Vereinnahmt, statt eine Szene zu zeigen | Die Szene: „Sonntagabend, der Schuhkarton mit Belegen steht noch da.“ |
| Gemeinsam-Opener | „Lass uns gemeinsam …“, „Lass uns über X sprechen“ | Einladung ohne Inhalt. Klingt nach Webinar | Mit dem Thema selbst anfangen |
| Video-Vorrede | „In diesem Reel zeige ich dir …“, „Bleib bis zum Ende dran“ | Die ersten Sekunden entscheiden (W5.1). Eine Ankündigung verschenkt sie | Direkt mit dem ersten Punkt |
| Aufmerksamkeit erbitten | „Hör auf zu scrollen!“, „Stopp!“ | Die Aussage muss stoppen, nicht die Bitte | Die stärkste Aussage nach vorn |
| Für-dich-Satz | „Dann ist dieser Beitrag für dich.“, „Dann bist du hier genau richtig.“ | Füllsatz zwischen Frage und Inhalt | Streichen |
| Fazit-Satz | „Zusammenfassend lässt sich sagen …“, „Am Ende des Tages …“ | Aufsatzschluss. Ein Beitrag braucht kein Fazit | Mit dem letzten Gedanken oder dem CTA enden |

## 3 Satzmuster

### 3.1 „Nicht X, sondern Y“ gehäuft

- **Beispiel:** „Nicht Schmerz, sondern Bewegung steht im Mittelpunkt. Nicht Druck, sondern Vertrauen.“
- **Warum:** Einmal ist eine echte Unterscheidung. Gehäuft wird es zur Schablone, die klug klingt
  und auf jedes Thema passt.
- **Besser:** Höchstens einmal pro Text, und nur, wenn X wirklich jemand denkt. Sonst nur Y sagen:
  „Wir fangen mit Bewegung an, auch wenn es noch zieht.“
- Gleiches gilt für „Nicht nur X, sondern auch Y“: zwei Sätze, oder den schwächeren Teil streichen.

### 3.2 „Es geht nicht um X. Es geht um Y.“

- **Beispiel:** „Es geht nicht um Training. Es geht um Haltung.“
- **Warum:** Abstrakter Kontrast, der weise klingt und nichts sagt. In Hooks eines der häufigsten
  KI-Muster [Erfahrungswert].
- **Besser:** Mit Y anfangen und Y konkret machen: „Wer im Büro sitzt, braucht zuerst einen anderen
  Stuhl, dann Übungen.“

### 3.3 Dreierreihen

- **Beispiel:** „Mehr Klarheit, mehr Ruhe und mehr Leichtigkeit.“ oder „Klar. Einfach. Wirksam.“
- **Warum:** Drei ist der Standardrhythmus generierter Texte. Hohl wird es, wenn die drei Begriffe
  austauschbar sind und keiner etwas Greifbares nennt.
- **Besser:** Eine natürliche Dreierreihe mit konkreten Dingen bleibt („Belege, Kontoauszüge und
  der letzte Bescheid“). Hohle Reihen werden zu zwei konkreten Dingen oder einem Beispiel. Ab der
  zweiten Reihe im selben Text prüfen, ab der dritten umbauen.

### 3.4 Enthüllungsfrage

- **Beispiel:** „Das Ergebnis? Sie konnte wieder schmerzfrei laufen.“, „Warum? Weil …“, „Der Haken?“
- **Warum:** Inszeniert eine Pointe. Leser kennen das Muster und überspringen die Frage.
- **Besser:** Die Antwort direkt in den Satz: „Nach sechs Wochen lief sie wieder ohne Schmerzen zum
  Bäcker.“

### 3.5 Ansagen statt Aussagen

- **Beispiel:** „Und genau das ist der Punkt.“, „Hier kommt der Clou:“, „Die Wahrheit ist:“,
  „Spoiler:“, „Lies das nochmal.“, „Lass das mal sacken.“, „Klingt verrückt? Ist es aber nicht.“
- **Warum:** Der Satz sagt dem Leser, dass etwas wichtig ist, statt es wichtig zu machen.
- **Besser:** Streichen. Ist der Satz davor stark, braucht er keine Ansage. Ist er schwach, hilft sie
  auch nicht.

### 3.6 Stakkato und Fragmentketten

- **Beispiel:** „Kein Stress. Keine Termine. Nur du.“, „Klar. Einfach. Wirksam.“, „Immer.“ als
  eigene Zeile
- **Warum:** Kurze Sätze wirken nur, wenn sie selten sind. Ketten davon sind die Handschrift von
  Texten, die menschlich wirken sollen.
- **Besser:** Höchstens zwei Fragmente pro Text. Ketten zu einem ganzen Satz verbinden: „Ohne Stress
  und ohne festen Termin, du kommst, wann es dir passt.“
- **Nicht verwechseln:** Ein Gedanke pro Zeile mit Leerzeile dazwischen ist normales
  Caption-Layout und bleibt. Das Muster ist das Fragment für die Dramatik, nicht der Umbruch.

### 3.7 Aufgesetzte Ehrlichkeit

- **Beispiel:** „Ganz ehrlich:“, „Mal ehrlich:“, „Hand aufs Herz:“, „Ich sag es, wie es ist:“,
  „Unpopuläre Meinung:“ vor einer Meinung, die fast alle teilen
- **Warum:** Kündigt Offenheit an, statt offen zu sein. Und unterstellt, der Rest sei es nicht.
- **Besser:** Streichen und die Aussage flach hinstellen. Wer etwas Unbequemes sagen will, nennt
  die Tatsache mit Datum: „Im März habe ich zwei Kunden verloren, weil ich zu spät geantwortet habe.“
  (nur echte Geschichten, G2)

### 3.8 Nominalstil

- **Beispiel:** „Die Berücksichtigung der Werbungskosten erfolgt durch die Einreichung der Belege.“
- **Warum:** Deutsche Schriftsprache in Reinform. Generierte Texte rutschen oft hinein, und im Reel
  kann man es kaum sprechen.
- **Besser:** Verben und eine handelnde Person: „Reich die Belege ein, dann zählen die
  Werbungskosten.“

### 3.9 Eingefügte Absicherungen (nur lesen)

- **Beispiel:** „Vielleicht ist das nicht für jeden etwas, aber möglicherweise hilft es dir.“
- **Warum:** Vorsicht, die der Autor nicht hatte. Macht jede Aussage weich.
- **Besser:** Klartext fügt nie Absicherungen ein. Stehen welche im Entwurf, die nicht in der
  Stimme stecken: streichen.

### 3.10 Gleicher Takt, gleicher Ton (nur lesen)

- **Beispiel:** Vier Sätze hintereinander, alle gleich lang, alle gleich gebaut, keine Reaktion,
  kein Detail.
- **Warum:** Wirkt wie aus einem Guss gegossen. Gleichzeitig ist ein künstliches Lang, Kurz, Lang,
  Kurz genauso auffällig.
- **Besser:** Nur den einen Satz ändern, der am meisten Inhalt trägt, zum Beispiel mit „weil“ oder
  „als“ an den Nachbarn hängen. Nie Abwechslung als Technik einbauen.

### 3.11 Rhetorische Frageketten (nur lesen)

- **Beispiel:** „Du bist müde? Du schläfst schlecht? Du weißt nicht weiter? Dann …“
- **Warum:** Der Hook fragt drei Dinge, damit sich irgendwer angesprochen fühlt. Trifft keinen genau.
- **Besser:** Eine Frage, die genau den Kernkunden aus `kernkunde.md` meint, oder gleich die Szene.

## 4 Typografie

| Muster | Warum es auffällt | So geht es besser |
|---|---|---|
| Gedankenstrich: langer Strich zwischen zwei Satzteilen | Auf dem Handy umständlich zu tippen, deshalb in handgeschriebenen Captions selten. Ob er allein ein KI-Zeichen ist, ist umstritten, viele Leser halten ihn dafür. In diesem Paket gilt: keine (Basis-Check B6) | Punkt, Komma oder Doppelpunkt. Ein Einschub geht auch in Klammern |
| Bis-Strich zwischen Zahlen | Kein KI-Muster, wird aber oft mit dem Gedankenstrich verwechselt | „bis“ ausschreiben: „8 bis 18 Uhr“ |
| Bindestrich mit Leerzeichen als Gedankenstrich | Von Hand getippt, aber dieselbe Satzlogik wie der Gedankenstrich | Einmal ist ein Hinweis, ab zwei ersetzen |
| Unsichtbare Zeichen (Nullbreite-Leerzeichen, geschützte Leerzeichen, Richtungsmarken, Byte-Order-Mark) | Entstehen beim Kopieren aus KI-Werkzeugen. Keine Tastatur tippt sie. Können Umbrüche, Hashtags und die Suche stören | Mit `pruefen.py --bereinigen` entfernen. Ohne Skript sind sie nicht sicher zu finden |
| Leeres Braille-Zeichen für Leerzeilen | Manche setzen es bewusst, damit Instagram Absätze stehen lässt | Bewusst gesetzt: bleibt. Das Skript meldet es nur |
| Emoji-Kette | Drei und mehr Emojis hintereinander wirken wie Deko aus dem Baukasten | Eins an der Stelle, die es trägt |
| Emoji-Aufzählung (jede Zeile beginnt mit Emoji, oft Haken oder Pfeil) | Das am stärksten nach Vorlage aussehende Element einer Caption | Schlichte Striche oder einfach Zeilenumbrüche |
| Typische KI-Emojis gemischt (Rakete, Funkeln, Flamme, Glühbirne, Zielscheibe) | Die Signatur generierter Captions | Höchstens eins, das zur Stimme passt |
| Zu viele Emojis für die Stimme | `stimme.md` sagt nie, selten oder gern. Mehr als die Stimme hergibt, wirkt fremd | Grenze im Skript: nie 0, selten 2, gern 6, ohne Angabe 3 [Schlussfolgerung] |
| Fett gesetzter Satzanfang („**Tipp:**“) | Kommt aus dem Chatfenster. Instagram zeigt die Sternchen | Weglassen. Gliederung über Zeilenumbruch |
| Schmuckschrift (fette oder kursive Unicode-Buchstaben) | Screenreader lesen sie als Einzelzeichen vor, die Suche findet die Wörter nicht | Normale Buchstaben |
| Mehrere Wörter in Großbuchstaben, gehäufte Ausrufezeichen | Lautstärke statt Inhalt | Ein Wort groß, höchstens ein oder zwei Ausrufezeichen |

**Bleibt immer:** deutsche Anführungszeichen („…“), Auslassungspunkte, Bindestriche in Wörtern
(„Erst-Termin“), Zeilenumbrüche und Leerzeilen.

## 5 Instagram-spezifisch

### 5.1 Generische CTAs

| Muster | Warum es auffällt | So geht es besser |
|---|---|---|
| „Was denkst du? Schreib es in die Kommentare!“ | Passt unter jeden Beitrag, also unter keinen. Niemand weiß, was er schreiben soll | Eine Frage, die nur zu diesem Beitrag passt, mit leichter Antwort: „Welchen der drei Fehler hast du schon gemacht? Schreib 1, 2 oder 3.“ |
| „Lass es mich in den Kommentaren wissen“, „Teile deine Gedanken“ | wie oben | wie oben |
| „Folge mir für mehr“ | Reflex. Sagt nicht, was mehr ist | Sagen, was kommt und für wen: „Nächste Woche: die Pendlerpauschale für Teilzeit.“ |
| „Markiere jemanden, der das braucht“, „Doppeltipp, wenn …“, „Like, wenn …“ | Engagement-Köder. Wirkt billig | „Schick das an jemanden, der …“ mit Person und Grund (zahlt auf Sends ein, W5) |
| „Speichern nicht vergessen!“ | Speichern ohne Grund | Grund dazu: „Speicher dir das für den nächsten Steuerbescheid.“ |
| „Link in Bio“ ohne Grund | Füllsatz | Sagen, was man dort findet |

Genau ein CTA pro Beitrag (Basis-Check B8). Welcher passt, folgt aus Kaufmerkmal M4
(`../instagram/wissen/kaufmerkmale.md`). Klartext prüft nur, ob er generisch klingt.

### 5.2 Hook-Muster

„Kennst du das?“, „Stell dir vor …“, „Bist du bereit …?“, „Du bist nicht allein“: Sie sind
nicht falsch, aber sehr verbreitet. Das Skript meldet sie als Hinweis. Besser ist meist die Szene
selbst als erster Satz. Bewertet wird der Hook im Skill `hook`, klartext ändert nur die Formulierung.

### 5.3 Bio

- „Ich helfe dir, X zu erreichen“ ist nur gut, wenn danach etwas Konkretes kommt: für wen, was
  sich ändert (siehe `../instagram/profil-check.md`, P2).
- Stichwortsalat mit Strichen oder senkrechten Linien („Coach | Mama | Kaffee“) sagt nichts darüber,
  was der Besucher bekommt.
- Haltungswörter („mit Leidenschaft“, „authentisch“) kosten in 150 Zeichen am meisten.

### 5.4 Story-Text

Sehr kurz und oft gesprochen. Fragmente sind hier normal. Auffällig sind veraltete Aufforderungen
(„Swipe up“, heute ist es ein Link-Sticker) und Sticker-Texte, die nur „Was sagst du?“ fragen.

## 6 Was bleibt

- Wörter und Wendungen aus `stimme.md`, Abschnitt 2, auch wenn sie in der Liste stehen
- Eigenheiten der Stimme: Kleinschreibung, „..“ als Pause, ein bewusstes Fragment, die eigenen
  ein bis drei Emojis
- Eine natürliche Dreierreihe mit konkreten Dingen
- Ein einmaliges „Nicht X, sondern Y“, wenn X wirklich jemand denkt
- Zahlen mit Bezug, Namen, Orte, Uhrzeiten, eigene Beobachtungen (eher mehr davon)
- Meinungen, auch deutliche. Ein durchgehend neutraler Ton ist selbst ein Muster
- Fachbegriffe, die der Kernkunde selbst benutzt
- Die Aussage. Klartext ändert, wie etwas gesagt wird, nie, was gesagt wird

## 7 Nach Format

| Format | Worauf achten |
|---|---|
| Caption | Die ersten 125 Zeichen zuerst (W5.2): Dort darf kein Opener und keine Ansage stehen. Pro Absatz zählen |
| Reel-Skript | Laut lesen. Jeder Satz, den die Person vor der Kamera nicht so sagen würde, wird umgebaut. Nominalstil und Schachtelsätze zuerst. Zahlen so schreiben, wie man sie spricht |
| Folientext | Kurz mit Absicht. Pro Folie zählen. Fragmente sind erlaubt, Stakkato über mehrere Folien nur als Hinweis. Nie Folien kürzen oder strecken, nur damit der Rhythmus wechselt |
| Bio | 150 Zeichen (W2.4). Jedes Floskel-Wort kostet hier am meisten. Keine Emoji-Ketten |
| Story-Text | Wenige Wörter, oft gesprochen. Fragmente normal, generische Sticker-Fragen ersetzen |

## 8 Liste erweitern

- **Für alle Accounts:** neuen Eintrag in `scripts/floskeln.json` anlegen (`anzeige`, `muster`,
  `ersatz`, bei `sofort` dazu `art` und `stufe`) und hier in der passenden Tabelle ergänzen. Das
  gehört ins Repo, als Vorschlag an den Herausgeber des Skills.
- **Für einen Account:** nie in der Liste löschen, denn ein Update des Skills überschreibt sie.
  Stattdessen in `stimme.md` eintragen: eigene Wörter unter „Wörter, die wir wirklich benutzen“,
  verbotene unter „Nie gesagt“. Das Skript liest beides.
