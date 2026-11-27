# Changelog

## 0.1.0 (in Arbeit)

- Gerüst des Repos: Plugin, Lizenz, Credits
- Skill `instagram`: Einrichtung über den Kernkunden, Design, Strategie, Profil-Check,
  Redaktionsplan, Nächster Schritt
- Gemeinsames Wissen in `skills/instagram/wissen/`: Instagram-Wissen mit Quelle und Stand,
  Ablage, Grundregeln, Kaufmerkmale
- Vorlagen für alle Nutzerdateien
- Skills der Produktion: `hook` (mit `hookscore.py`), `reel` (mit `beats.py`), `karussell`
  (mit `folien_pruefen.py`), `story`, `caption` (mit `caption_pruefen.py`), `bild`,
  `wiederverwenden`
- Skills fürs Lernen: `beobachten` (mit `laden.py` für Apify), `auswerten` (mit `faktor.py`)
- `klartext`: deutscher Humanizer mit `pruefen.py` und erweiterbarer Floskelliste
- Gemeinsames Wissen ergänzt: Story-Sticker, Antworten auf Stories, sicherer Bereich fürs
  Reel-Cover, Links in der Caption, Beobachtung in der Ablage, Aufruf der Skripte

## Umzug (2026-11-27)

- Repo umgezogen von `SvenHaferkamp/instagram-skill` nach `SvenHaferkamp/instagram-cockpit`, mit Historie.
- Aufbau als Marketplace mit Plugin-Ordnern: der Skill liegt jetzt unter `plugins/instagram/`.
  Installation: `/plugin marketplace add SvenHaferkamp/instagram-cockpit`, dann
  `/plugin install instagram@instagram-cockpit`.
- Platz für das zweite Plugin `cockpit` (Oberfläche als Claude Artifact), in Arbeit auf dem Branch `cockpit-muster`.
