#!/usr/bin/env python3
"""Prüft den Folienplan eines Karussells in einer Beitragsdatei.

Aufruf:  python3 folien_pruefen.py "instagram/beitraege/2026-12-03 Karussell Titel.md"

Erwartet Folien im Aufbau aus briefing.md:

    ### Folie 1 · TITEL
    - **Überschrift:** ...
    - **Alt-Text:** ...

Prüft: Wörter je Feld, Folienzahl, Titel vorn, CTA hinten, Alt-Text, Folie 2,
Gedankenstriche und offene Platzhalter. Nur Standardbibliothek.
"""

import re
import sys

# Wortgrenzen je Seitentyp und Feld (briefing.md, Erfahrungswert)
GRENZEN = {
    "TITEL": {"Überschrift": 8, "Unterzeile": 12},
    "TEXT": {"Überschrift": 8, "Text": 15},
    "SATZ": {"Satz": 10},
    "ZITAT": {"Zitat": 20},
    "FRAGE": {"Überschrift": 8, "Text": 15},
    "SCHRITTE": {"Überschrift": 8, "Punkt": 10},
    "LISTE": {"Überschrift": 8, "Punkt": 10},
    "ZAHL": {"Überschrift": 8, "Text": 15},
    "BILD": {"Überschrift": 5, "Text": 12},
    "VERGLEICH": {"Überschrift": 8, "A": 10, "B": 10},
    "ÜBERSICHT": {"Überschrift": 8, "Punkt": 8},
    "CTA": {"Überschrift": 8, "Zeile": 12},
}
PUNKTE_ANZAHL = {"SCHRITTE": (2, 4), "LISTE": (2, 4), "ÜBERSICHT": (2, 5)}
ZAHLWOERTER = {
    "zwei": 2, "drei": 3, "vier": 4, "fünf": 5, "sechs": 6,
    "sieben": 7, "acht": 8, "neun": 9, "zehn": 10,
}
ANLAUF = ("bevor", "wie gesagt", "zuerst", "also", "erstmal", "erst mal", "kurz vorab")

KOPF = re.compile(r"^###\s+Folie\s+(\d+)\s*[·|:\-]?\s*([A-ZÄÖÜ]+)?", re.I)
FELD = re.compile(r"^\s*[-*]\s+\*\*([^*:]+):?\*\*:?\s*(.*)$")
PUNKT = re.compile(r"^\s{2,}(?:\d+[.)]|[-*])\s+(.*)$")


def woerter(text):
    text = re.sub(r"\{\{[^}]*\}\}", "X", text)
    text = text.replace("**", "")
    return [w for w in text.split() if re.search(r"\w", w)]


def lies_folien(zeilen):
    folien = []
    aktuell = None
    feld = None
    for zeile in zeilen:
        kopf = KOPF.match(zeile)
        if kopf:
            aktuell = {
                "nr": int(kopf.group(1)),
                "typ": (kopf.group(2) or "").upper(),
                "felder": {},
                "punkte": [],
            }
            folien.append(aktuell)
            feld = None
            continue
        if aktuell is None:
            continue
        if zeile.startswith("## ") or zeile.startswith("### "):
            aktuell = None
            continue
        f = FELD.match(zeile)
        if f:
            feld = f.group(1).strip()
            aktuell["felder"][feld] = f.group(2).strip()
            continue
        p = PUNKT.match(zeile)
        if p and feld == "Punkte":
            aktuell["punkte"].append(p.group(1).strip())
    return folien


def pruefe(pfad):
    with open(pfad, encoding="utf-8") as datei:
        inhalt = datei.read()
    folien = lies_folien(inhalt.splitlines())
    fehler, hinweise, offen = [], [], []

    print(f"Karussell-Prüfung: {pfad}\n")
    if not folien:
        print("Keine Folien gefunden. Erwartet werden Überschriften wie „### Folie 1 · TITEL“.")
        return 1

    for folie in folien:
        typ = folie["typ"]
        grenzen = GRENZEN.get(typ)
        teile = []
        if grenzen is None:
            fehler.append(f"Folie {folie['nr']}: unbekannter Seitentyp „{typ or 'fehlt'}“")
            grenzen = {}
        for feldname, grenze in grenzen.items():
            if feldname == "Punkt":
                continue
            if feldname in folie["felder"]:
                anzahl = len(woerter(folie["felder"][feldname]))
                zeichen = "ok" if anzahl <= grenze else "zu lang"
                teile.append(f"{feldname} {anzahl}/{grenze}")
                if anzahl > grenze:
                    fehler.append(
                        f"Folie {folie['nr']}: {feldname} hat {anzahl} Wörter, erlaubt sind {grenze}. Kürzen oder teilen")
        if "Punkt" in grenzen:
            von, bis = PUNKTE_ANZAHL[typ]
            n = len(folie["punkte"])
            teile.append(f"Punkte {n}")
            if not von <= n <= bis:
                fehler.append(f"Folie {folie['nr']}: {n} Punkte, erlaubt sind {von} bis {bis}")
            for i, punkt in enumerate(folie["punkte"], 1):
                anzahl = len(woerter(punkt))
                if anzahl > grenzen["Punkt"]:
                    fehler.append(
                        f"Folie {folie['nr']}, Punkt {i}: {anzahl} Wörter, erlaubt sind {grenzen['Punkt']}")
        print(f"  Folie {folie['nr']:>2} · {typ:<10} " + "  ".join(teile))

    anzahl = len(folien)
    nummern = [f["nr"] for f in folien]
    print(f"\nFolien: {anzahl}")
    if nummern != list(range(1, anzahl + 1)):
        fehler.append(f"Foliennummern sind nicht fortlaufend: {nummern}")
    if anzahl > 20:
        fehler.append(f"{anzahl} Folien. Instagram erlaubt höchstens 20 (W4.5)")
    elif anzahl < 3:
        fehler.append("Weniger als 3 Folien. Das ist eher ein Einzelbild (Skill bild)")
    elif not 5 <= anzahl <= 12:
        hinweise.append(f"{anzahl} Folien liegen außerhalb der üblichen Angaben von 5 bis 12 (W4.6, Test-Idee). Begründen")

    erste, letzte = folien[0], folien[-1]
    if erste["typ"] not in ("TITEL", "BILD"):
        fehler.append("Folie 1 ist weder TITEL noch BILD")
    if letzte["typ"] != "CTA":
        fehler.append("Die letzte Folie ist kein CTA")
    for folie in folien[1:]:
        if folie["typ"] == "TITEL":
            fehler.append(f"Folie {folie['nr']}: TITEL gehört nur auf Folie 1")
    for folie in folien[:-1]:
        if folie["typ"] == "CTA":
            fehler.append(f"Folie {folie['nr']}: CTA vor der letzten Folie. Genau ein CTA, ganz am Ende")
    for folie in folien:
        if folie["typ"] == "ÜBERSICHT" and folie["nr"] != anzahl - 1:
            hinweise.append(f"Folie {folie['nr']}: ÜBERSICHT steht meist direkt vor dem CTA")

    if anzahl >= 2:
        zweite = folien[1]
        kopf2 = (zweite["felder"].get("Überschrift") or zweite["felder"].get("Satz")
                 or zweite["felder"].get("Zitat") or "")
        if not kopf2:
            fehler.append("Folie 2 hat keine eigene Überschrift. Sie ist der zweite Einstieg (W10)")
        elif kopf2.lower().startswith(ANLAUF):
            hinweise.append("Folie 2 beginnt mit einem Anlauf. Sie muss ohne Folie 1 funktionieren")

    for folie in folien:
        bild = folie["felder"].get("Bild", "").lower()
        braucht = folie["nr"] == 1 or (bild and not bild.startswith(("kein", "ohne", "-")))
        if braucht and not folie["felder"].get("Alt-Text"):
            fehler.append(f"Folie {folie['nr']}: Alt-Text fehlt")

    titel = erste["felder"].get("Überschrift", "").lower()
    zahl = re.search(r"\b(\d{1,2})\b", titel)
    genannt = int(zahl.group(1)) if zahl else None
    if genannt is None:
        for wort, wert in ZAHLWOERTER.items():
            if re.search(rf"\b{wort}\b", titel):
                genannt = wert
                break
    if genannt:
        hinweise.append(f"Die Titelfolie nennt {genannt}. Prüfen, ob genau {genannt} Punkte folgen")

    striche = inhalt.count(chr(0x2013)) + inhalt.count(chr(0x2014))
    if striche:
        fehler.append(f"{striche} Gedankenstrich(e) in der Datei. Durch Punkt, Komma oder Doppelpunkt ersetzen")
    platzhalter = sorted(set(re.findall(r"\{\{[^}]*\}\}", inhalt)))
    offen.extend(platzhalter)

    print("\nErgebnis")
    if fehler:
        print("  Zu ändern:")
        for f in fehler:
            print(f"    - {f}")
    if hinweise:
        print("  Hinweise:")
        for h in hinweise:
            print(f"    - {h}")
    if offen:
        print("  Offen: " + ", ".join(offen))
    if not fehler and not hinweise and not offen:
        print("  Alles in Ordnung.")
    print("\nDas Skript zählt nur. Ob das Cover das Wischen verdient, prüft der Mensch.")
    return 1 if fehler else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Aufruf: python3 folien_pruefen.py <Beitragsdatei.md>")
        sys.exit(2)
    try:
        sys.exit(pruefe(sys.argv[1]))
    except FileNotFoundError:
        print(f"Datei nicht gefunden: {sys.argv[1]}")
        sys.exit(2)
