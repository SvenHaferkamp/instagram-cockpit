# Instagram-Skill für Claude Code

Für Selbstständige und kleine Firmen, die Instagram selbst bespielen wollen und kein
Instagram-Vorwissen haben. Das Fachwissen steckt im Skill, die Entscheidungen triffst du.

Der Skill fängt beim Wichtigsten an: bei deinen Kunden. Wer sie sind, was sie umtreibt und
was du für sie löst, bestimmt jeden Hook, jede Caption und jeden Plan. Ob du an Firmen oder
an Privatleute verkaufst, leitet er daraus selbst ab.

**Gepostet wird von dir.** Der Skill schreibt Entwürfe und legt Dateien an. Er veröffentlicht
nichts und verschickt nichts.

## Was drin ist

| Phase | Skill | Wofür |
|---|---|---|
| Aufsetzen und Planung | `instagram` | Einrichtung, Design, Strategie, Profil-Check, Redaktionsplan. Und die Frage „Was ist als Nächstes dran?“ |
| Produktion | `hook` | 3 Hook-Varianten mit Bewertung, für jedes Format |
| | `reel` | Skript, Texte im Bild, Beat-Sheet mit Zeiten |
| | `karussell` | Titelfolie, Folientexte, Folienplan |
| | `story` | Story-Abfolge mit Stickern und Ziel |
| | `caption` | Bildunterschrift mit Prüfung der ersten Zeile und Hashtags |
| | `bild` | Einzelbild und Reel-Cover: Text, Bildidee, Gestaltungsbriefing |
| | `wiederverwenden` | Aus Podcast, Video, Newsletter oder LinkedIn-Post werden Beiträge |
| Lernen | `beobachten` | Was bei anderen in deiner Nische funktioniert |
| | `auswerten` | Was bei dir funktioniert hat und was nicht |
| quer | `klartext` | Nimmt typische KI-Formulierungen aus jedem Text |

Stand 0.1.0: Alle elf Skills sind gebaut und einzeln geprüft. Der Test mit echten Accounts steht
noch aus.

## So fängst du an

1. Leg einen Ordner für deinen Account an, z. B. `Instagram Praxis Müller`.
2. Öffne ihn in Claude Code (Desktop-App, Tab „Code“, oder im Terminal).
3. Schreib: **„Richte Instagram für mich ein.“**

Der Skill legt im Ordner einen Unterordner `instagram/` an. Dort liegt alles, was zu deinem
Account gehört. Hast du eine Website, gib den Link mit: Dann muss er viel weniger fragen.

Danach reicht meist: **„Was ist als Nächstes dran?“**

## Installation

### Mit GitHub (empfohlen, Updates mit einem Befehl)

In Claude Code:

```
/plugin marketplace add SvenHaferkamp/instagram-cockpit
/plugin install instagram@instagram-cockpit
```

Updates: `/plugin marketplace update instagram-cockpit`, danach Claude Code neu starten.

### Ohne GitHub-Konto

1. Auf der GitHub-Seite des Repos oben rechts auf **Code**, dann **Download ZIP**. Dafür brauchst
   du kein Konto.
2. ZIP entpacken.
3. Alle Ordner aus `plugins/instagram/skills/` nach `~/.claude/skills/` kopieren (auf Windows:
   `C:\Users\DEINNAME\.claude\skills\`). Fehlt der Ordner, leg ihn an.
4. Claude Code neu starten.

Updates bekommst du so nicht automatisch. Der Skill sagt dir Bescheid, wenn sein Wissen älter
als sechs Monate ist. Dann lohnt es sich, die ZIP neu zu laden.

## Was du dazu nehmen kannst (alles freiwillig)

| Werkzeug | Wofür |
|---|---|
| Python 3 | Genauere Prüfungen: Zeichenzahl, Sprechdauer, versteckte Zeichen. Ohne Python schätzt Claude und sagt dir das |
| Apify | Zahlen von Instagram automatisch laden, für `beobachten` und `auswerten`. Ohne Apify schickst du Screenshots |
| Metricool | Beiträge einplanen und Zahlen sammeln |
| Google Drive | Liegt dein Account-Ordner in einem Drive-Ordner auf dem Rechner, ist er automatisch mit deinem Team geteilt |
| Obsidian | Liest die Dateien im Ordner `instagram/` besonders angenehm. Jeder Texteditor geht auch |

## Was der Skill nicht macht

Posten, Kommentare oder Nachrichten beantworten, Videos schneiden. Für den Videoschnitt kommt
ein eigener Skill.

## Mitmachen

Fehler und Ideen gern als Issue. Ändert sich eine Instagram-Regel, freue ich mich über einen
Hinweis mit Quelle.

## Lizenz

MIT. Der Skill baut auf Arbeiten von Jake Schincariol, Sergey Bulaev und NicoJunk auf, siehe
[CREDITS.md](CREDITS.md).

Gebaut von Sven Haferkamp, Sales-Coach und Scale-up Coach.
