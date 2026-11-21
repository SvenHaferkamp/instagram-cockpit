#!/usr/bin/env python3
"""
pruefen.py: findet typische KI-Muster in einem deutschen Text.

Was es prüft (Kürzel wie in SKILL.md):
  K1  unsichtbare Zeichen (Nullbreite-Zeichen, geschützte Leerzeichen und ähnliche)
  K2  Gedankenstriche, Bis-Striche, Bindestriche als Gedankenstrich
  K3  Floskel-Dichte pro Absatz und im ganzen Text
  K4  Muster, die schon beim ersten Treffer auffallen (Opener, Enthüllungsfragen,
      aufgesetzte Ehrlichkeit, generische CTAs, Reste aus dem KI-Werkzeug)
  K5  Kontraste („Nicht X, sondern Y“) und Dreierreihen, grob
  K6  Rhythmus: Fragmente, Stakkato, Nominalstil, Großbuchstaben, Ausrufezeichen
  K7  Emojis und Formatierung (Emoji-Ketten, Emoji-Aufzählungen, Fett-Schrift)

K8 (Stimme erhalten) kann kein Skript prüfen. Das bleibt Lesearbeit.

Die Floskelliste steht in floskeln.json neben diesem Skript und ist erweiterbar.
Wörter, die in instagram/stimme.md als „wirklich benutzt“ stehen, zählen nie als Floskel.

Aufruf
  python3 pruefen.py text.txt
  python3 pruefen.py text.txt --format reel
  python3 pruefen.py - < text.txt
  python3 pruefen.py text.txt --stimme pfad/zu/stimme.md
  python3 pruefen.py text.txt --bereinigen          schreibt text.bereinigt.txt
  python3 pruefen.py - --bereinigen -o sauber.txt

Rückgabewert: 0 bereit, 1 überarbeiten, 2 blockiert (offene {{Platzhalter}}).
Nur Standardbibliothek, Python 3.8 oder neuer.
"""

import argparse
import bisect
import json
import os
import re
import sys
import unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
LISTE = os.path.join(HIER, "floskeln.json")

FLAGS = re.IGNORECASE | re.MULTILINE

# Striche, als Escape geschrieben, damit diese Datei selbst keine enthält
STRICHE = {
    "\u2013": "Halbgeviertstrich",
    "\u2014": "Geviertstrich",
    "\u2012": "Ziffernstrich",
    "\u2015": "Querstrich",
}

# Unsichtbare Zeichen: Name und was --bereinigen tut ("weg" oder "leer")
UNSICHTBAR = {
    0x200B: ("Nullbreite-Leerzeichen (Zero Width Space)", "weg"),
    0x200C: ("Nullbreite-Nichtverbinder", "weg"),
    0x200D: ("Nullbreite-Verbinder außerhalb eines Emojis", "weg"),
    0x2060: ("Wortverbinder", "weg"),
    0xFEFF: ("Byte-Order-Mark", "weg"),
    0x00AD: ("weiches Trennzeichen", "weg"),
    0x034F: ("Graphem-Verbinder", "weg"),
    0x180E: ("mongolischer Vokaltrenner", "weg"),
    0x061C: ("arabische Richtungsmarke", "weg"),
    0x200E: ("Richtungsmarke links nach rechts", "weg"),
    0x200F: ("Richtungsmarke rechts nach links", "weg"),
    0x2061: ("unsichtbarer Operator", "weg"),
    0x2062: ("unsichtbares Malzeichen", "weg"),
    0x2063: ("unsichtbarer Trenner", "weg"),
    0x2064: ("unsichtbares Pluszeichen", "weg"),
    0x115F: ("Hangul-Füllzeichen", "weg"),
    0x1160: ("Hangul-Füllzeichen", "weg"),
    0x3164: ("Hangul-Füllzeichen", "weg"),
    0xFFA0: ("Hangul-Füllzeichen", "weg"),
    0x00A0: ("geschütztes Leerzeichen", "leer"),
    0x202F: ("schmales geschütztes Leerzeichen", "leer"),
    0x2007: ("Ziffern-Leerzeichen", "leer"),
    0x2009: ("schmales Leerzeichen", "leer"),
    0x200A: ("Haar-Leerzeichen", "leer"),
    0x2002: ("Halbgeviert-Leerzeichen", "leer"),
    0x2003: ("Geviert-Leerzeichen", "leer"),
    0x2004: ("Drittelgeviert-Leerzeichen", "leer"),
    0x2005: ("Viertelgeviert-Leerzeichen", "leer"),
    0x2006: ("Sechstelgeviert-Leerzeichen", "leer"),
    0x2008: ("Interpunktions-Leerzeichen", "leer"),
    0x205F: ("mathematisches Leerzeichen", "leer"),
    0x3000: ("ideografisches Leerzeichen", "leer"),
}
BRAILLE_LEER = 0x2800  # wird oft bewusst für Leerzeilen genutzt: nur Hinweis, bleibt stehen

FORMATE = ["text", "caption", "reel", "folie", "bio", "story"]

WORT = re.compile(r"[A-Za-zÄÖÜäöüß0-9]+(?:['’-][A-Za-zÄÖÜäöüß0-9]+)*")
SATZ = re.compile(r"[^.!?\n]+[.!?]*")
PLATZHALTER = re.compile(r"\{\{[^{}\n]*\}\}")
NOMEN_ABSTRAKT = re.compile(r"\b[A-ZÄÖÜ][a-zäöüß]+(?:ung|heit|keit|tion|sion|tät|ismus)(?:en)?\b")
NOMEN_KETTE = re.compile(r"(?:ung|heit|keit|tion|sion|tät|ismus)(?:en)?\s+(?:der|des|zur|zum|von)\b")
FUNKTIONSVERB = re.compile(r"\b(?:erfolg(?:t|en)|statt(?:finden|findet)|findet\s+\w*\s*statt|vorgenommen|durchgeführt"
                           r"|zur\s+Verfügung|in\s+Anspruch|zum\s+Einsatz|zur\s+Anwendung|in\s+Betracht)\b", re.I)
GROSS = re.compile(r"\b[A-ZÄÖÜ]{2,}\b(?:\s+\b[A-ZÄÖÜ]{2,}\b){2,}")
FETT_ZEILE = re.compile(r"(?m)^[ \t]*(?:\*\*|__)[^*_\n]{1,60}(?:\*\*|__)")
FETT_IRGENDWO = re.compile(r"\*\*[^*\n]{1,80}\*\*")
LISTENZEILE = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s")

ITEM = r"[A-Za-zÄÖÜäöüß]+(?:\s+[A-Za-zÄÖÜäöüß]+){0,2}"
DREIER = re.compile(rf"({ITEM}),\s+({ITEM}),?\s+(?:und|oder|&)\s+({ITEM})")


# ---------------------------------------------------------------- Hilfen

def ist_emoji(cp):
    return (0x1F000 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or 0x2B00 <= cp <= 0x2BFF
            or 0x2300 <= cp <= 0x23FF or cp in (0x3030, 0x303D, 0x3297, 0x3299))


def ist_emoji_anhang(cp):
    return (cp in (0xFE0F, 0xFE0E, 0x20E3) or 0x1F3FB <= cp <= 0x1F3FF
            or 0xE0020 <= cp <= 0xE007F)


def emoji_gruppen(text):
    """Liefert (start, ende) je Emoji. Hautfarben, Verbinder und Flaggen zählen als ein Emoji."""
    gruppen = []
    i, n = 0, len(text)
    while i < n:
        cp = ord(text[i])
        if not ist_emoji(cp):
            i += 1
            continue
        start = i
        regional = 0x1F1E6 <= cp <= 0x1F1FF
        i += 1
        if regional and i < n and 0x1F1E6 <= ord(text[i]) <= 0x1F1FF:
            i += 1
        while i < n:
            c = ord(text[i])
            if ist_emoji_anhang(c):
                i += 1
            elif c == 0x200D and i + 1 < n and ist_emoji(ord(text[i + 1])):
                i += 2
            else:
                break
        gruppen.append((start, i))
    return gruppen


class Text:
    def __init__(self, roh):
        self.roh = roh
        self.zeilenstarts = [0] + [m.end() for m in re.finditer(r"\n", roh)]

    def zeile(self, pos):
        return bisect.bisect_right(self.zeilenstarts, pos)

    def spalte(self, pos):
        return pos - self.zeilenstarts[self.zeile(pos) - 1] + 1

    def ausschnitt(self, start, ende, rand=22):
        z = self.zeile(start)
        zs = self.zeilenstarts[z - 1]
        ze = self.roh.find("\n", start)
        ze = len(self.roh) if ze == -1 else ze
        a = max(zs, start - rand)
        b = min(ze, max(ende, start + 1) + rand)
        teil = self.roh[a:b]
        sichtbar = []
        for ch in teil:
            cp = ord(ch)
            if cp != 0x200D and (cp in UNSICHTBAR or (unicodedata.category(ch) == "Cf"
                                                       and not ist_emoji_anhang(cp))):
                sichtbar.append(f"[U+{cp:04X}]")
            else:
                sichtbar.append(ch)
        s = "".join(sichtbar).strip()
        return ("…" if a > zs else "") + s + ("…" if b < ze else "")


def absaetze(roh):
    """Absätze mit Startposition. Trenner ist eine Leerzeile."""
    teile, pos = [], 0
    for m in re.finditer(r"\n[ \t ]*\n", roh):
        teile.append((pos, roh[pos:m.start()]))
        pos = m.end()
    teile.append((pos, roh[pos:]))
    return [(p, t) for p, t in teile if t.strip()]


def saetze(roh):
    return [(m.start(), m.group(0)) for m in SATZ.finditer(roh) if m.group(0).strip()]


def woerter(s):
    return WORT.findall(s)


# ---------------------------------------------------------------- Stimme

def liste_aus_zeile(zeile):
    if "{{" in zeile:
        return []
    wert = zeile.split(":", 1)[1] if ":" in zeile else ""
    wert = wert.replace("**", "").strip()
    teile = re.split(r"[,;·]", wert)
    sauber = []
    for t in teile:
        t = t.strip().strip("„“\"'‚‘’ .")
        if t and len(t) <= 60:
            sauber.append(t)
    return sauber


def stimme_lesen(pfad):
    info = {"pfad": pfad, "benutzt": [], "nie": [], "emojis": None}
    try:
        with open(pfad, encoding="utf-8") as f:
            zeilen = f.read().splitlines()
    except OSError:
        return None
    for z in zeilen:
        if "wirklich benutzen" in z or "wirklich benutzt" in z:
            info["benutzt"] += liste_aus_zeile(z)
        elif "Nie gesagt" in z:
            info["nie"] += liste_aus_zeile(z)
        elif "Emojis:" in z:
            wert = z.split("Emojis:", 1)[1].lower()
            treffer = [w for w in ("nie", "selten", "gern") if re.search(rf"\b{w}\b", wert)]
            if len(treffer) == 1:
                info["emojis"] = treffer[0]
    return info


def ausgenommen(muster, benutzt):
    for w in benutzt:
        try:
            if re.search(muster, w, FLAGS):
                return w
        except re.error:
            return None
    return None


# ---------------------------------------------------------------- Prüfungen

class Befund:
    def __init__(self, k, stufe, pos, ende, was, ersatz=""):
        self.k, self.stufe, self.pos, self.ende, self.was, self.ersatz = k, stufe, pos, ende, was, ersatz


def k1_unsichtbar(t, emoji_pos):
    out = []
    for i, ch in enumerate(t.roh):
        cp = ord(ch)
        if i in emoji_pos:
            continue
        if cp == BRAILLE_LEER:
            out.append(Befund("K1", "hinweis", i, i + 1,
                              "leeres Braille-Zeichen (U+2800)",
                              "oft bewusst für Leerzeilen gesetzt. Dann stehen lassen"))
            continue
        if cp in UNSICHTBAR:
            name = UNSICHTBAR[cp][0]
        elif unicodedata.category(ch) in ("Cf", "Zl", "Zp") or 0xE0000 <= cp <= 0xE007F:
            name = unicodedata.name(ch, "unbenanntes Steuerzeichen").lower()
        else:
            continue
        out.append(Befund("K1", "überarbeiten", i, i + 1, f"{name} (U+{cp:04X})",
                          "entfernen, z. B. mit --bereinigen"))
    return out


def k2_striche(t):
    out = []
    roh = t.roh
    for i, ch in enumerate(roh):
        if ch not in STRICHE:
            continue
        links = roh[:i].rstrip()[-1:] if roh[:i].rstrip() else ""
        rechts = roh[i + 1:].lstrip()[:1]
        if links.isdigit() and rechts.isdigit():
            out.append(Befund("K2", "hinweis", i, i + 1, f"{STRICHE[ch]} als Bis-Strich",
                              "„bis“ ausschreiben: „10 bis 12 Uhr“"))
        else:
            out.append(Befund("K2", "überarbeiten", i, i + 1, f"Gedankenstrich ({STRICHE[ch]})",
                              "Punkt, Komma oder Doppelpunkt"))
    for m in re.finditer(r"--+", roh):
        out.append(Befund("K2", "überarbeiten", m.start(), m.end(), "doppelter Bindestrich",
                          "Punkt, Komma oder Doppelpunkt"))
    halbe = []
    for m in re.finditer(r"(?<=\S)[ \t]+-[ \t]+(?=\S)", roh):
        z0 = t.zeilenstarts[t.zeile(m.start()) - 1]
        if LISTENZEILE.match(roh[z0:m.start() + 3]):
            continue
        l, r = roh[m.start() - 1], roh[m.end()]
        if l.isdigit() and r.isdigit():
            out.append(Befund("K2", "hinweis", m.start(), m.end(), "Bindestrich als Bis-Strich",
                              "„bis“ ausschreiben"))
        else:
            halbe.append(m)
    for m in halbe:
        stufe = "überarbeiten" if len(halbe) >= 2 else "hinweis"
        out.append(Befund("K2", stufe, m.start(), m.end(), "Bindestrich mit Leerzeichen als Gedankenstrich",
                          "Punkt, Komma oder Doppelpunkt"))
    return out


def k3_dichte(t, liste, benutzt, ausnahmen):
    out = []
    eintraege = []
    for e in liste["woerter"]:
        w = ausgenommen(e["muster"], benutzt)
        if w:
            ausnahmen.append(f"{e['anzeige']} (stimme.md: „{w}“)")
            continue
        eintraege.append((re.compile(e["muster"], FLAGS), e))
    gesamt_treffer = 0
    gesamt_woerter = len(woerter(t.roh))
    for pos, abs_text in absaetze(t.roh):
        treffer = []
        for rx, e in eintraege:
            for m in rx.finditer(abs_text):
                treffer.append((pos + m.start(), pos + m.end(), e))
        gesamt_treffer += len(treffer)
        if len(treffer) >= 3:
            namen = ", ".join(sorted({x[2]["anzeige"] for x in treffer}))
            out.append(Befund("K3", "überarbeiten", treffer[0][0], treffer[0][1],
                              f"{len(treffer)} Floskeln in einem Absatz: {namen}",
                              "Absatz neu schreiben, nicht Wort für Wort tauschen"))
        elif len(treffer) == 2:
            namen = ", ".join(x[2]["anzeige"] for x in treffer)
            out.append(Befund("K3", "hinweis", treffer[0][0], treffer[0][1],
                              f"2 Floskeln in einem Absatz: {namen}", "Grenzfall, eine ersetzen reicht"))
        elif len(treffer) == 1:
            out.append(Befund("K3", "info", treffer[0][0], treffer[0][1],
                              f"einzeln: {treffer[0][2]['anzeige']}", "allein kein Fehler"))
    if gesamt_woerter >= 40:
        dichte = gesamt_treffer * 100 / gesamt_woerter
        if dichte >= 5:
            out.append(Befund("K3", "überarbeiten", 0, 0,
                              f"Gesamtdichte {dichte:.1f} Floskeln pro 100 Wörter", "unter 3 kommen"))
        elif dichte >= 3:
            out.append(Befund("K3", "hinweis", 0, 0,
                              f"Gesamtdichte {dichte:.1f} Floskeln pro 100 Wörter", "unter 3 kommen"))
    return out, gesamt_treffer, gesamt_woerter


def k4_sofort(t, liste, benutzt, nie, ausnahmen):
    out = []
    eintraege = list(liste["sofort"])
    for w in nie:
        muster = r"\b" + r"\s+".join(re.escape(x) for x in w.split()) + r"\w*"
        eintraege.append({"art": "nie gesagt (stimme.md)", "stufe": "überarbeiten",
                          "anzeige": w, "muster": muster, "ersatz": "steht in stimme.md unter „Nie gesagt“"})
    for e in eintraege:
        w = ausgenommen(e["muster"], benutzt)
        if w:
            ausnahmen.append(f"{e['anzeige']} (stimme.md: „{w}“)")
            continue
        for m in re.finditer(e["muster"], t.roh, FLAGS):
            if not m.group(0).strip():
                continue
            out.append(Befund("K4", e["stufe"], m.start(), m.end(), f"{e['art']}: {e['anzeige']}",
                              e["ersatz"]))
    return out


def k5_kontrast_dreier(t, liste):
    out = []
    for z in liste["zaehlen"]:
        treffer = list(re.finditer(z["muster"], t.roh, FLAGS))
        n = len(treffer)
        if n >= z["ueberarbeiten_ab"]:
            stufe = "überarbeiten"
        elif n >= z["hinweis_ab"]:
            stufe = "hinweis"
        else:
            continue
        for m in treffer:
            out.append(Befund("K5", stufe, m.start(), m.end(), f"{z['anzeige']} ({n}× im Text)", z["ersatz"]))

    abstrakt = set(liste["abstrakt"])
    natuerlich = []
    for m in DREIER.finditer(t.roh):
        teile = [m.group(1), m.group(2), m.group(3)]
        hohl = (not re.search(r"\d", m.group(0))
                and all(any(w.lower() in abstrakt for w in teil.split()) for teil in teile))
        if hohl:
            out.append(Befund("K5", "überarbeiten", m.start(), m.end(),
                              "hohle Dreierreihe (austauschbare Begriffe)",
                              "zwei konkrete Dinge nennen, oder ein Beispiel"))
        else:
            natuerlich.append(m)
    if len(natuerlich) >= 2:
        stufe = "überarbeiten" if len(natuerlich) >= 3 else "hinweis"
        for m in natuerlich:
            out.append(Befund("K5", stufe, m.start(), m.end(), f"Dreierreihe ({len(natuerlich)}× im Text)",
                              "eine natürliche ist erlaubt, die anderen zu zwei oder vier Teilen umbauen"))

    # Anapher: drei kurze Sätze hintereinander mit gleichem ersten Wort
    for pos, abs_text in absaetze(t.roh):
        s = saetze(abs_text)
        for i in range(len(s) - 2):
            drei = s[i:i + 3]
            erste = [woerter(x[1])[:1] for x in drei]
            if all(erste) and len({e[0].lower() for e in erste}) == 1 and all(len(woerter(x[1])) <= 5 for x in drei):
                out.append(Befund("K5", "hinweis", pos + drei[0][0], pos + drei[2][0] + len(drei[2][1]),
                                  f"Dreierreihe als Anapher („{erste[0][0]} … {erste[0][0]} … {erste[0][0]} …“)",
                                  "prüfen, ob die drei Teile wirklich verschieden sind"))
                break
    return out


def k6_rhythmus(t, fmt):
    out = []
    fragmente = []
    for pos, abs_text in absaetze(t.roh):
        s = saetze(abs_text)
        lauf = []
        for start, satz in s:
            abs_pos = pos + start
            z0 = t.zeilenstarts[t.zeile(abs_pos) - 1]
            listenpunkt = bool(LISTENZEILE.match(t.roh[z0:abs_pos + 4]))
            w = woerter(satz)
            kurz = 0 < len(w) <= 3 and satz.rstrip().endswith((".", "!")) and not listenpunkt
            if kurz:
                lauf.append((abs_pos, satz))
                if len(w) <= 2:
                    fragmente.append((abs_pos, satz))
            else:
                if len(lauf) >= 3:
                    out.append(Befund("K6", "hinweis" if fmt == "folie" else "überarbeiten",
                                      lauf[0][0], lauf[-1][0] + len(lauf[-1][1]),
                                      f"Stakkato: {len(lauf)} Kurzsätze hintereinander",
                                      "zu einem ganzen Satz verbinden"))
                lauf = []
        if len(lauf) >= 3:
            out.append(Befund("K6", "hinweis" if fmt == "folie" else "überarbeiten",
                              lauf[0][0], lauf[-1][0] + len(lauf[-1][1]),
                              f"Stakkato: {len(lauf)} Kurzsätze hintereinander", "zu einem ganzen Satz verbinden"))
        for start, satz in s:
            nomen = NOMEN_ABSTRAKT.findall(satz)
            if len(nomen) >= 3 and (NOMEN_KETTE.search(satz) or FUNKTIONSVERB.search(satz)):
                rat = "Verben statt Hauptwörter. Beim Sprechen besonders hölzern" if fmt == "reel" else "Verben statt Hauptwörter"
                out.append(Befund("K6", "hinweis", pos + start, pos + start + len(satz),
                                  f"Nominalstil ({', '.join(nomen[:4])})", rat))
    if fmt not in ("folie", "bio", "story") and len(fragmente) > 2:
        liste_f = ", ".join("„" + s.strip() + "“" for _, s in fragmente[:6])
        out.append(Befund("K6", "hinweis", fragmente[0][0], fragmente[0][0] + len(fragmente[0][1]),
                          f"{len(fragmente)} Fragmente für Dramatik: {liste_f}",
                          "höchstens zwei pro Text, die anderen an den Satz davor hängen"))
    for m in GROSS.finditer(t.roh):
        out.append(Befund("K6", "hinweis", m.start(), m.end(), "mehrere Wörter in Großbuchstaben",
                          "höchstens ein Wort, Wirkung über die Wortwahl"))
    ausrufe = t.roh.count("!")
    if "!!" in t.roh or ausrufe > 3:
        p = t.roh.find("!")
        out.append(Befund("K6", "hinweis", p, p + 1, f"{ausrufe} Ausrufezeichen", "höchstens eins oder zwei"))
    return out


def k7_emoji(t, gruppen, liste, emoji_stil):
    out = []
    n = len(gruppen)
    grenzen = {"nie": 0, "selten": 2, "gern": 6}
    grenze = grenzen.get(emoji_stil, 3)
    if n > grenze:
        stufe = "überarbeiten" if emoji_stil else "hinweis"
        quelle = f"stimme.md: {emoji_stil}" if emoji_stil else "ohne Angabe in stimme.md"
        p = gruppen[0][0]
        out.append(Befund("K7", stufe, p, gruppen[0][1], f"{n} Emojis, Grenze {grenze} ({quelle})",
                          "nur Emojis behalten, die etwas zeigen oder gliedern"))
    # Ketten
    kette = [gruppen[0]] if gruppen else []
    ketten = []
    for a, b in zip(gruppen, gruppen[1:]):
        zwischen = t.roh[a[1]:b[0]]
        if zwischen.strip(" \t") == "":
            kette.append(b)
        else:
            if len(kette) >= 3:
                ketten.append(kette)
            kette = [b]
    if len(kette) >= 3:
        ketten.append(kette)
    for k in ketten:
        out.append(Befund("K7", "überarbeiten", k[0][0], k[-1][1], f"Emoji-Kette ({len(k)} hintereinander)",
                          "höchstens eins an dieser Stelle"))
    # Emoji-Aufzählung
    zeilen_mit = [g for g in gruppen
                  if t.roh[t.zeilenstarts[t.zeile(g[0]) - 1]:g[0]].strip() == ""]
    if len(zeilen_mit) >= 3:
        out.append(Befund("K7", "hinweis", zeilen_mit[0][0], zeilen_mit[0][1],
                          f"Emoji-Aufzählung ({len(zeilen_mit)} Zeilen beginnen mit Emoji)",
                          "schlichte Striche oder Zeilenumbrüche"))
    # KI-Signatur
    ki = set(liste.get("ki_emojis", []))
    gefunden = sorted({t.roh[a:b] for a, b in gruppen if t.roh[a:b].rstrip("️") in ki
                       or t.roh[a:b] in ki})
    if len(gefunden) >= 3:
        out.append(Befund("K7", "hinweis", gruppen[0][0], gruppen[0][1],
                          f"typische KI-Emojis gemischt: {' '.join(gefunden)}", "eins behalten, das zur Stimme passt"))
    # Formatierung
    for m in FETT_ZEILE.finditer(t.roh):
        out.append(Befund("K7", "überarbeiten", m.start(), m.end(), "fett gesetzter Satzanfang (Markdown)",
                          "Instagram zeigt die Sternchen. Weglassen"))
    zeilen_fett = {m.start() for m in FETT_ZEILE.finditer(t.roh)}
    for m in FETT_IRGENDWO.finditer(t.roh):
        if not any(abs(m.start() - z) < 4 for z in zeilen_fett):
            out.append(Befund("K7", "hinweis", m.start(), m.end(), "Markdown-Fett im Text",
                              "Instagram zeigt die Sternchen"))
    for m in re.finditer(r"[\U0001D400-\U0001D7FF]+(?:\s+[\U0001D400-\U0001D7FF]+)*", t.roh):
        out.append(Befund("K7", "überarbeiten", m.start(), m.end(), "Schmuckschrift (Unicode-Fett oder Kursiv)",
                          "normale Buchstaben. Screenreader und Suche lesen das nicht"))
    return out


# ---------------------------------------------------------------- Bereinigen

def bereinigen(roh, emoji_pos):
    neu, entfernt = [], 0
    for i, ch in enumerate(roh):
        cp = ord(ch)
        if i in emoji_pos or cp == BRAILLE_LEER:
            neu.append(ch)
            continue
        if cp in UNSICHTBAR:
            entfernt += 1
            neu.append(" " if UNSICHTBAR[cp][1] == "leer" else "")
        elif unicodedata.category(ch) in ("Zl", "Zp"):
            entfernt += 1
            neu.append("\n")
        elif unicodedata.category(ch) == "Cf" or 0xE0000 <= cp <= 0xE007F:
            entfernt += 1
        else:
            neu.append(ch)
    return "".join(neu), entfernt


# ---------------------------------------------------------------- Ausgabe

TITEL = {
    "K1": "Unsichtbare Zeichen",
    "K2": "Striche",
    "K3": "Floskel-Dichte",
    "K4": "Muster mit Sofort-Wirkung",
    "K5": "Kontraste und Dreierreihen",
    "K6": "Rhythmus",
    "K7": "Emojis und Formatierung",
}


def ausgeben(t, befunde, kopf, max_zeilen):
    print(kopf)
    print("=" * 64)
    for k in ["K1", "K2", "K3", "K4", "K5", "K6", "K7"]:
        eigene = [b for b in befunde if b.k == k and b.stufe != "info"]
        info = [b for b in befunde if b.k == k and b.stufe == "info"]
        if any(b.stufe == "überarbeiten" for b in eigene):
            status = "überarbeiten"
        elif eigene:
            status = "Hinweis"
        else:
            status = "ok"
        print(f"\n{k} {TITEL[k]:<28} {status}")
        eigene.sort(key=lambda b: (b.pos, b.k))
        for b in eigene[:max_zeilen]:
            ort = f"Z{t.zeile(b.pos)}" if b.ende > 0 else "Text"
            marke = "!" if b.stufe == "überarbeiten" else "·"
            print(f"  {marke} {ort}: {b.was}")
            if b.ende > 0:
                print(f"      „{t.ausschnitt(b.pos, b.ende)}“")
            if b.ersatz:
                print(f"      Vorschlag: {b.ersatz}")
        if len(eigene) > max_zeilen:
            print(f"  … und {len(eigene) - max_zeilen} weitere")
        if info and k == "K3":
            namen = ", ".join(sorted({b.was.replace('einzeln: ', '') for b in info}))
            print(f"  einzeln und unbedenklich: {namen}")
    print("\nK8 Stimme erhalten              von Hand prüfen (siehe SKILL.md)")


def main():
    ap = argparse.ArgumentParser(
        description="Findet typische KI-Muster in deutschen Texten für Instagram.")
    ap.add_argument("datei", help="Textdatei, oder - für die Eingabe über stdin")
    ap.add_argument("--format", choices=FORMATE, default="text",
                    help="caption, reel, folie, bio, story oder text (Standard)")
    ap.add_argument("--stimme", help="Pfad zu stimme.md. Standard: instagram/stimme.md im aktuellen Ordner")
    ap.add_argument("--ohne-stimme", action="store_true", help="stimme.md nicht lesen")
    ap.add_argument("--liste", default=LISTE, help="andere Floskelliste (JSON)")
    ap.add_argument("--bereinigen", action="store_true",
                    help="unsichtbare Zeichen entfernen und eine Kopie schreiben. Sonst ändert sich nichts")
    ap.add_argument("-o", "--ausgabe", help="Ziel für --bereinigen")
    ap.add_argument("--alle", action="store_true", help="alle Fundstellen zeigen, nicht nur die ersten 12 je Prüfung")
    args = ap.parse_args()

    try:
        with open(args.liste, encoding="utf-8") as f:
            liste = json.load(f)
    except (OSError, ValueError) as e:
        print(f"Floskelliste nicht lesbar: {args.liste} ({e})")
        sys.exit(3)

    if args.datei == "-":
        roh = sys.stdin.read()
        quelle = "Eingabe"
    else:
        try:
            with open(args.datei, encoding="utf-8") as f:
                roh = f.read()
        except OSError as e:
            print(f"Datei nicht lesbar: {args.datei} ({e})")
            sys.exit(3)
        quelle = os.path.basename(args.datei)

    stimme = None
    if not args.ohne_stimme:
        pfad = args.stimme or os.path.join(os.getcwd(), "instagram", "stimme.md")
        if os.path.exists(pfad):
            stimme = stimme_lesen(pfad)
        elif args.stimme:
            print(f"Hinweis: stimme.md nicht gefunden unter {args.stimme}")
    benutzt = stimme["benutzt"] if stimme else []
    nie = stimme["nie"] if stimme else []
    emoji_stil = stimme["emojis"] if stimme else None

    t = Text(roh)
    gruppen = emoji_gruppen(roh)
    emoji_pos = {i for a, b in gruppen for i in range(a, b)}

    ausnahmen = []
    befunde = []
    befunde += k1_unsichtbar(t, emoji_pos)
    befunde += k2_striche(t)
    k3, treffer, n_woerter = k3_dichte(t, liste, benutzt, ausnahmen)
    befunde += k3
    befunde += k4_sofort(t, liste, benutzt, nie, ausnahmen)
    befunde += k5_kontrast_dreier(t, liste)
    befunde += k6_rhythmus(t, args.format)
    befunde += k7_emoji(t, gruppen, liste, emoji_stil)

    offen = PLATZHALTER.findall(roh)

    if stimme:
        st = f"{os.path.relpath(stimme['pfad'])}"
        if benutzt:
            st += f", {len(benutzt)} eigene Wörter"
        if nie:
            st += f", {len(nie)} Nie-Wörter"
        if emoji_stil:
            st += f", Emojis {emoji_stil}"
    else:
        st = "keine stimme.md, allgemeine Regeln [Annahme]"
    kopf = (f"klartext · Prüfung · {quelle} · Format: {args.format}\n"
            f"Stimme: {st}\n"
            f"Umfang: {len(roh.strip())} Zeichen, {n_woerter} Wörter, {len(absaetze(roh))} Absätze, "
            f"{len(gruppen)} Emojis, {treffer} Floskel-Treffer")
    ausgeben(t, befunde, kopf, 10_000 if args.alle else 12)

    if ausnahmen:
        print("\nAusgenommen, weil in stimme.md als eigenes Wort: " + "; ".join(sorted(set(ausnahmen))))

    if offen:
        status, code = "blockiert", 2
    elif any(b.stufe == "überarbeiten" for b in befunde):
        status, code = "überarbeiten", 1
    else:
        status, code = "bereit", 0
    zu_tun = sorted({b.k for b in befunde if b.stufe == "überarbeiten"})
    hinweise = sorted({b.k for b in befunde if b.stufe == "hinweis"})
    print("\n" + "-" * 64)
    print(f"Ergebnis: {status}")
    if zu_tun:
        print("Überarbeiten bei: " + ", ".join(zu_tun))
    if hinweise:
        print("Hinweise bei: " + ", ".join(hinweise) + " (lesen und entscheiden)")
    if offen:
        print("Offen: " + ", ".join(dict.fromkeys(offen)))
    print("Das Skript zählt Muster. Ob ein Treffer zur Stimme gehört, entscheidet das Lesen.")

    if args.bereinigen:
        sauber, n = bereinigen(roh, emoji_pos)
        if args.ausgabe:
            ziel = args.ausgabe
        elif args.datei == "-":
            print("\n--bereinigen mit stdin braucht -o ZIELDATEI.")
            sys.exit(3)
        else:
            stamm, endung = os.path.splitext(args.datei)
            ziel = f"{stamm}.bereinigt{endung or '.txt'}"
        if os.path.abspath(ziel) == os.path.abspath(args.datei):
            print("\nDas Ziel ist die Originaldatei. Bitte eine andere Datei angeben.")
            sys.exit(3)
        with open(ziel, "w", encoding="utf-8") as f:
            f.write(sauber)
        print(f"\nBereinigt: {n} unsichtbare Zeichen entfernt oder durch normale Leerzeichen ersetzt.")
        print(f"Kopie: {ziel}. Das Original ist unverändert. Alles andere bleibt, wie es war.")

    sys.exit(code)


if __name__ == "__main__":
    main()
