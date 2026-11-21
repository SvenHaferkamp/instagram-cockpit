#!/usr/bin/env python3
"""
caption_pruefen.py: prüft eine Instagram-Caption und zeigt, was im Feed vor "mehr" steht.

Instagram zeigt im Feed etwa die ersten 125 Zeichen der Caption, der Rest steht hinter
"mehr" (Instagram-Wissen W5.2, Richtwert, hängt vom Gerät ab). Das Skript zeigt diesen
Ausschnitt als Kasten, so wie ein Fremder ihn beim Scrollen sieht, und prüft danach die
Punkte, die sich zählen lassen.

Aufruf
  python3 caption_pruefen.py caption.txt
  python3 caption_pruefen.py caption.txt --suchbegriffe "steuererklärung,steuerberaterin münster"
  python3 caption_pruefen.py caption.txt --schnitt 110
  pbpaste | python3 caption_pruefen.py -

Nur Standardbibliothek. Idee und Aufbau nach caption.py von Jake Schincariol (MIT),
neu geschrieben für deutsche Captions.
"""

import argparse
import re
import sys
import textwrap

GRENZE = 2200          # höchstens 2.200 Zeichen (W5.3)
SCHNITT = 125          # etwa so viel zeigt der Feed (W5.2)
HASHTAGS_MIN = 3       # 3 bis 5 Hashtags (Skill caption, W6.1)
HASHTAGS_MAX = 5       # Obergrenze (W6.1)

HASHTAG_RE = re.compile(r"(?<![\w#])#\w+", re.UNICODE)
MENTION_RE = re.compile(r"(?<![\w@])@[\w.]+", re.UNICODE)
LINK_RE = re.compile(
    r"https?://\S+|\bwww\.\S+|\b[\w-]+\.(?:de|com|at|ch|net|org|io|eu|info|shop)(?:/\S*)?\b",
    re.IGNORECASE | re.UNICODE,
)
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
STRICHE_RE = re.compile("[\u2013\u2014]")
SATZENDE_RE = re.compile(r"[.!?…]+[\"'“”»«)]*(?=\s|$)")

ZAHLWOERTER = (
    "eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf zwanzig dreißig "
    "hundert tausend million millionen halb hälfte doppelt dreifach erste ersten zweite "
    "dritte vierte fünfte"
).split()
ZEITWOERTER = (
    "montag dienstag mittwoch donnerstag freitag samstag sonntag januar februar märz april "
    "mai juni juli august september oktober november dezember minuten minute stunden "
    "stunde tage tagen wochen woche monate monaten jahre jahren uhr euro prozent"
).split()
KONKRET_RE = re.compile(
    r"\d|[€%]|„[^“]{3,}“|\"[^\"]{3,}\"|\b(?:" + "|".join(ZAHLWOERTER + ZEITWOERTER) + r")\b",
    re.IGNORECASE | re.UNICODE,
)

# Jede Art zählt einmal. Zwei verschiedene Arten sind zwei CTAs.
CTA_ARTEN = [
    ("Stichwort kommentieren", re.compile(
        r"\b(?i:kommentier\w*|schreib\w*)\b[^.!?\n]{0,40}\b[A-ZÄÖÜ]{3,}\b[^.!?\n]{0,30}"
        r"(?i:kommentar|unten|darunter)|"
        r"\b(?i:kommentier\w*)\s+(?:mit\s+)?[\"„]?[A-ZÄÖÜ]{3,}\b", re.UNICODE)),
    ("DM oder Nachricht", re.compile(
        r"\b(?:schreib\w*|schick\w*)\s+(?:mir|uns)\s+(?:eine?\s+)?(?:dm|nachricht|direkt)"
        r"|\bper\s+dm\b|\bin\s+die\s+dm\b|\b(?:schreiben|schicken)\s+sie\s+(?:mir|uns)\b",
        re.IGNORECASE)),
    ("Speichern", re.compile(r"\bspeicher\w*\b", re.IGNORECASE)),
    ("Weiterschicken", re.compile(
        r"\b(?:schick|send|teil|leite|schicken|senden|teilen)\w*\s+(?:das|den\s+beitrag|"
        r"diesen\s+beitrag|es|ihn|sie\s+das)\b[^.!?\n]{0,20}\ban\b|\bteil\w*\s+(?:das|es)\s+mit\b",
        re.IGNORECASE)),
    ("Link in der Bio", re.compile(
        r"\blink\s+(?:in\s+(?:der|meiner|unserer)\s+bio|im\s+profil)\b", re.IGNORECASE)),
    ("Termin oder Buchung", re.compile(
        r"\b(?:buch\w*|vereinbar\w*|sicher\w*)\b[^.!?\n]{0,30}\b(?:termin|platz|gespräch|"
        r"erstgespräch|beratung)\b|\btermin\w*\s+(?:buchen|vereinbaren|sichern)\b",
        re.IGNORECASE)),
    ("Vorbeikommen", re.compile(
        r"\b(?:komm|kommen\s+sie|schau|schauen\s+sie)\s+(?:\w+\s+){0,3}vorbei\b", re.IGNORECASE)),
    ("Folgen", re.compile(r"\b(?:folg\w*\s+(?:mir|uns)|folgen\s+sie)\b", re.IGNORECASE)),
]


def lesen(pfad):
    if pfad == "-":
        return sys.stdin.read()
    with open(pfad, encoding="utf-8") as f:
        return f.read()


def ohne_hashtag_block(text):
    """Text ohne die Hashtag-Zeilen am Ende."""
    zeilen = text.rstrip().split("\n")
    while zeilen and (not zeilen[-1].strip() or
                      all(w.startswith("#") or w in ".·" for w in zeilen[-1].split())):
        zeilen.pop()
    return "\n".join(zeilen)


def letzter_absatz(text):
    absaetze = [a for a in re.split(r"\n\s*\n", ohne_hashtag_block(text)) if a.strip()]
    return absaetze[-1] if absaetze else ""


PAARE = [
    # Zwei Treffer im selben Satz, die zusammen ein CTA sind.
    ("Stichwort kommentieren", "DM oder Nachricht"),   # "Kommentiere X, ich schick dir die DM"
    ("Termin oder Buchung", "Link in der Bio"),        # "Buch einen Termin über den Link in der Bio"
]


def ctas_finden(text):
    inhalt = ohne_hashtag_block(text)
    arten = []
    for satz in re.split(r"(?<=[.!?…])\s+|\n+", inhalt):
        im_satz = [name for name, muster in CTA_ARTEN if muster.search(satz)]
        for behalten, weg in PAARE:
            if behalten in im_satz and weg in im_satz:
                im_satz.remove(weg)
        arten.extend(a for a in im_satz if a not in arten)
    if "?" in letzter_absatz(text):
        arten.append("Frage am Ende")
    return arten


def tausender(n):
    return f"{n:,}".replace(",", ".")


def kasten(fenster, abgeschnitten, breite=52):
    print("\n  SO SIEHT ES IM FEED AUS")
    print("  +" + "-" * (breite + 2) + "+")
    zeilen = []
    for roh in fenster.split("\n"):
        zeilen.extend(textwrap.wrap(roh, breite) or [""])
    for zeile in zeilen[:8]:
        print(f"  | {zeile:<{breite}} |")
    ende = "… mehr" if abgeschnitten else "(ganze Caption sichtbar)"
    print("  +" + "-" * (breite + 2 - len(ende) - 2) + f" {ende} +")


def erster_satz(text):
    m = SATZENDE_RE.search(text)
    ende_zeile = text.find("\n")
    kandidaten = [p for p in (m.end() if m else -1, ende_zeile) if p > 0]
    return text[: min(kandidaten)] if kandidaten else text


def pruefen(roh, schnitt, suchbegriffe):
    text = roh.strip()
    zeichen = len(text)
    fenster = text[:schnitt]
    abgeschnitten = zeichen > schnitt
    erste_zeile = text.split("\n")[0].strip() if text else ""
    satz1 = erster_satz(text).strip()
    tags = HASHTAG_RE.findall(text)
    links = LINK_RE.findall(MENTION_RE.sub(" ", text))
    ctas = ctas_finden(text)
    ergebnisse = []

    def zeile(status, name, detail):
        ergebnisse.append((status, name, detail))

    # Länge
    if zeichen > GRENZE:
        zeile("WARNUNG", "Länge", f"{tausender(zeichen)} von {tausender(GRENZE)} Zeichen, "
                               f"{tausender(zeichen - GRENZE)} zu viel (W5.3)")
    else:
        zeile("OK", "Länge", f"{tausender(zeichen)} von {tausender(GRENZE)} Zeichen")

    # Erste Zeile und Bruch im Gedanken
    if not erste_zeile:
        zeile("WARNUNG", "Erste Zeile", "beginnt mit einer Leerzeile")
    elif erste_zeile[0] in "#@":
        zeile("WARNUNG", "Erste Zeile",
              "beginnt mit Hashtag oder Erwähnung. Der wertvollste Platz gehört einem Satz")
    elif EMOJI_RE.match(erste_zeile):
        zeile("WARNUNG", "Erste Zeile", "beginnt mit einem Emoji. Mit dem Gedanken anfangen")
    elif len(satz1) > schnitt:
        bruch = text[max(0, schnitt - 25):schnitt].split("\n")[-1]
        zeile("WARNUNG", "Gedanke bricht ab",
              f"erster Satz hat {len(satz1)} Zeichen, der Feed schneidet bei etwa {schnitt} "
              f"mitten hinein: „…{bruch}“. Kürzen oder bewusst als Spannungsbogen setzen")
    else:
        zeile("OK", "Gedanke fertig", f"erster Satz hat {len(satz1)} Zeichen, steht ganz im Feed")

    # Konkretheit
    funde = KONKRET_RE.findall(fenster)
    if funde:
        zeile("OK", "Konkret", f"{len(funde)} Zahl(en), Zeit- oder Mengenangabe(n) oder Zitat(e) "
                               "im sichtbaren Teil. Namen und Orte prüfst du selbst")
    else:
        zeile("WARNUNG", "Konkret", "weder Zahl noch Zeitangabe noch Zitat im sichtbaren Teil. "
                                    "Steht ein Name oder Ort drin, ist es in Ordnung")

    # Hashtags
    allgemein = {"#reels", "#reel", "#explore", "#explorepage", "#instagood", "#viral",
                 "#fyp", "#foryou", "#foryoupage", "#love", "#follow", "#follow4follow",
                 "#like4like", "#likeforlike", "#instadaily", "#trending", "#photooftheday",
                 "#viralreels", "#reelsinstagram", "#instagram"}
    schwach = [t for t in tags if t.lower() in allgemein]
    im_fenster = sorted({t for t in tags if t in fenster})
    if len(tags) > HASHTAGS_MAX:
        zeile("WARNUNG", "Hashtags", f"{len(tags)} Hashtags, höchstens {HASHTAGS_MAX} (W6.1)")
    elif len(tags) < HASHTAGS_MIN:
        zeile("WARNUNG", "Hashtags", f"{len(tags)} Hashtag(s), vorgesehen sind "
                                     f"{HASHTAGS_MIN} bis {HASHTAGS_MAX} (hashtags.md)")
    elif schwach:
        zeile("WARNUNG", "Hashtags", f"{len(tags)} Hashtags, davon allgemein: "
                                     f"{', '.join(schwach)}. Die beschreiben nichts")
    else:
        zeile("OK", "Hashtags", f"{len(tags)}: {' '.join(tags)}")
    if im_fenster:
        zeile("WARNUNG", "Hashtag-Platz", f"{', '.join(im_fenster)} steht im sichtbaren Teil. "
                                          "Hashtags ans Ende")

    # CTAs
    if len(ctas) == 1:
        zeile("OK", "CTA", f"genau einer: {ctas[0]}")
    elif not ctas:
        zeile("WARNUNG", "CTA", "keinen erkannt. Was soll jemand nach dem Lesen tun? "
                                "Eigene Formulierung? Dann prüfst du selbst")
    else:
        zeile("WARNUNG", "CTA", f"{len(ctas)} erkannt ({', '.join(ctas)}). Genau einer (B8)")

    # Links
    if links:
        zeile("WARNUNG", "Links", f"{len(links)} Link(s) im Text: {', '.join(links[:3])}. "
                                  "Nicht klickbar. In die Bio, Story oder DM")
    else:
        zeile("OK", "Links", "kein Link im Text")

    # Gedankenstriche
    striche = len(STRICHE_RE.findall(text))
    if striche:
        zeile("WARNUNG", "Gedankenstriche", f"{striche} gefunden. Mit Punkt, Komma oder "
                                            "Doppelpunkt anschließen")
    else:
        zeile("OK", "Gedankenstriche", "keine")

    # Suchbegriffe
    if suchbegriffe:
        klein = text.lower()
        da = [s for s in suchbegriffe if s.lower() in klein]
        fehlt = [s for s in suchbegriffe if s.lower() not in klein]
        im_satz1 = [s for s in da if s.lower() in satz1.lower()]
        if not da:
            zeile("WARNUNG", "Suchbegriffe", f"keiner gefunden. Fehlt: {', '.join(fehlt)}")
        elif not im_satz1:
            zeile("WARNUNG", "Suchbegriffe", f"{len(da)} von {len(suchbegriffe)} da, aber keiner "
                                             "im ersten Satz (W5.5)"
                  + (f". Fehlt: {', '.join(fehlt)}" if fehlt else ""))
        else:
            zeile("OK", "Suchbegriffe", f"{len(da)} von {len(suchbegriffe)} da, im ersten Satz: "
                                        f"{', '.join(im_satz1)}"
                  + (f". Nicht drin: {', '.join(fehlt)}" if fehlt else ""))

    return {"zeichen": zeichen, "fenster": fenster, "abgeschnitten": abgeschnitten,
            "tags": tags, "ctas": ctas, "ergebnisse": ergebnisse}


def ausgeben(e):
    kopf = (f"CAPTION-PRÜFUNG · {tausender(e['zeichen'])} von {tausender(GRENZE)} Zeichen · "
            f"{len(e['tags'])} Hashtag(s) · {len(e['ctas'])} CTA(s)")
    print("\n" + kopf)
    print("=" * max(len(kopf), 62))
    kasten(e["fenster"], e["abgeschnitten"])
    print()
    for status, name, detail in e["ergebnisse"]:
        print(f"  {status:<8} {name:<18} {detail}")
    print("-" * max(len(kopf), 62))
    warnungen = sum(1 for s, _, _ in e["ergebnisse"] if s == "WARNUNG")
    if warnungen:
        print(f"  Ergebnis: {warnungen} Warnung(en). Beheben oder offen begründen.\n")
    else:
        print("  Ergebnis: alles OK. Inhalt, Stimme und Alt-Text prüfst du trotzdem selbst.\n")
    return warnungen


def main():
    ap = argparse.ArgumentParser(description="Prüft eine Instagram-Caption.")
    ap.add_argument("datei", nargs="?", default="-", help="Textdatei mit der Caption, - für Eingabe")
    ap.add_argument("--schnitt", type=int, default=SCHNITT,
                    help=f"Zeichen vor „mehr“ (Standard {SCHNITT})")
    ap.add_argument("--suchbegriffe", default="",
                    help="Suchbegriffe aus kernkunde.md, mit Komma getrennt")
    args = ap.parse_args()
    try:
        roh = lesen(args.datei)
    except OSError as fehler:
        print(f"Datei nicht lesbar: {fehler}")
        sys.exit(2)
    begriffe = [s.strip() for s in args.suchbegriffe.split(",") if s.strip()]
    warnungen = ausgeben(pruefen(roh, args.schnitt, begriffe))
    sys.exit(1 if warnungen else 0)


if __name__ == "__main__":
    main()
