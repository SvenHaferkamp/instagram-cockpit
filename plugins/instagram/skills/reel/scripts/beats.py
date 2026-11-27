#!/usr/bin/env python3
"""
beats.py: macht aus einem Reel-Skript ein Beat-Sheet mit Zeitmarken, bevor gedreht wird.

Rechnet die Sprechdauer jeder Zeile aus der Wortzahl und dem Sprechtempo,
stapelt die Zeiten zu Zeitmarken und warnt bei den fünf Fehlern, die ein Reel
im Schnitt kosten:

  1. Hook länger als 3 Sekunden
  2. Einstellung länger als 4 Sekunden ohne Wechsel
  3. Abschnitt ohne Konkretes (drei Beats hintereinander ohne Zahl, Zeit,
     Zitat, Beispiel oder Bildanweisung)
  4. Kein Loop (das Ende greift kein Wort vom Anfang auf)
  5. Länge mehr als 20 Prozent neben dem Ziel (nur mit --ziel)

Dazu ein Hinweis bei Füll-Einstieg (Begrüßung, Vorrede, „Stopp“).

Die Zeiten sind eine Schätzung aus der Wortzahl. Gut genug zum Planen, kein
Ersatz fürs Mitstoppen. Das eigene Tempo steht in stimme.md (Abschnitt 4,
Sprechtempo). Ohne Angabe rechnet das Skript mit 150 Wörtern pro Minute.

Aufbau der Skriptdatei, eine Zeile pro Beat (eine Einstellung):

  HOOK: Drei Belege fehlen, und dein Finanzamt schätzt.
  (zeigt den Schuhkarton) Das sehe ich jeden März.
  TEXT: Vorher 6 Stunden. Nachher 40 Minuten.
  [3s] (Nahaufnahme: Ordner wird zugeklappt)
  CTA: Schick das an jemanden, der noch Belege sucht.

  WORT:      Abschnitt am Zeilenanfang in Großbuchstaben, z. B. HOOK, PROBLEM,
             LÖSUNG, BEWEIS, PAYOFF, CTA, LOOP. Optional
  TEXT:      Beat ohne Sprache, nur Text im Bild. Die Standzeit reicht, um den
             Text zweimal zu lesen (Schätzung: 0,6 s pro Wort, mindestens 1,5 s)
  [3s]       feste Dauer für diesen Beat, z. B. bei Bildern ohne Text
  ( … )      Regieanweisung. Zählt nicht als gesprochen, zählt als Bild
  LOOP: (…)  Loop nur im Bild, z. B. letzte Einstellung gleich der ersten
  # …        Kommentarzeile, wird übersprungen

Aufruf
  python3 beats.py skript.txt
  python3 beats.py skript.txt --ziel 30
  python3 beats.py skript.txt --wpm 165 --ziel 45
  python3 beats.py skript.txt --json
"""

import argparse
import json
import re
import sys

BUCHSTABEN = "A-Za-zÄÖÜäöüß"
WORT_RE = re.compile(r"[" + BUCHSTABEN + r"0-9€%{}]+(?:[-'’.,:][" + BUCHSTABEN + r"0-9]+)*")
SATZ_RE = re.compile(r"[^.!?]+[.!?]*")
REGIE_RE = re.compile(r"\([^)]*\)")
DAUER_RE = re.compile(r"^\[\s*(\d+(?:[.,]\d+)?)\s*s(?:ek(?:unden)?)?\s*\]\s*", re.IGNORECASE)
LABEL_RE = re.compile(r"^([A-ZÄÖÜ][A-ZÄÖÜ ]{1,20}):\s*")
ZITAT_RE = re.compile(r"[„\"“»«‚‘][^„\"“»«]{3,}[“\"”«»‘’]")
PLATZHALTER_RE = re.compile(r"\{\{[^}]*\}\}")
BEISPIEL_RE = re.compile(r"(?i)\b(z\. ?b\.|zum beispiel|etwa|wie bei|stell dir vor)\b")

ZAHLWOERTER = {
    "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
    "elf", "zwölf", "zwanzig", "dreißig", "vierzig", "fünfzig", "hundert",
    "tausend", "million", "hälfte", "halbe", "doppelt", "zweimal", "dreimal",
}
EINHEITEN = {
    "euro", "€", "cent", "prozent", "%", "sekunden", "minute", "minuten",
    "stunde", "stunden", "tage", "tagen", "woche", "wochen", "monat", "monate",
    "jahr", "jahre", "jahren", "uhr", "km", "kilo",
}
ZEITPUNKTE = {
    "montag", "dienstag", "mittwoch", "donnerstag", "freitag", "samstag",
    "sonntag", "januar", "februar", "märz", "april", "mai", "juni", "juli",
    "august", "september", "oktober", "november", "dezember", "gestern",
}
STOPPWOERTER = {
    "aber", "alle", "alles", "also", "auch", "auf", "aus", "bei", "bin", "bis",
    "bist", "das", "dass", "dein", "deine", "dem", "den", "denn", "der", "des",
    "die", "dies", "diese", "dir", "doch", "dort", "du", "durch", "ein", "eine",
    "einem", "einen", "einer", "eines", "er", "es", "euch", "für", "hab",
    "habe", "haben", "hast", "hat", "hier", "ich", "ihr", "ihre", "im", "in",
    "ist", "ja", "jetzt", "kann", "kannst", "kein", "keine", "mal", "man",
    "mehr", "mein", "meine", "mich", "mir", "mit", "muss", "musst", "nach",
    "nicht", "noch", "nur", "oder", "schon", "sein", "sich", "sie", "sind",
    "so", "und", "uns", "unser", "von", "vor", "war", "was", "weil", "wenn",
    "wer", "wie", "wir", "wird", "wirst", "zu", "zum", "zur", "dann", "denn",
    "schick", "speicher", "folge", "kommentier", "kommentiere", "jemanden",
    "link", "bio", "viele", "vieles", "einfach", "wirklich", "immer", "etwas",
    "sehr", "eigentlich", "heute", "dieses", "diesem", "diesen", "genau",
    "leider", "gerade", "gibt", "geht", "macht", "machen", "will", "würde",
}

FUELL_RE = re.compile(r"(?i)^\s*(hallo|hi|hey|moin|servus|guten (morgen|tag|abend)|herzlich willkommen|willkommen"
                      r"|stopp?\b|in diesem (video|reel)|heute (zeige|erkläre|erzähle|spreche|möchte|geht es)"
                      r"|ich (möchte|will) (dir|euch|ihnen)|lasst? uns)")

HOOK_GRENZE = 3.0
BEAT_GRENZE = 4.0
LEERLAUF = 3
TOLERANZ = 0.20


def komma(zahl, stellen=1):
    return f"{zahl:.{stellen}f}".replace(".", ",")


def zeitmarke(sek):
    m, s = divmod(sek, 60)
    return f"{int(m)}:{s:04.1f}".replace(".", ",")


def woerter(text):
    return WORT_RE.findall(PLATZHALTER_RE.sub(" platzhalter ", text))


def ist_konkret(roh, gesprochen, regie):
    if regie:
        return True
    if ZITAT_RE.search(roh) or PLATZHALTER_RE.search(roh) or BEISPIEL_RE.search(roh):
        return True
    for w in woerter(gesprochen):
        k = w.lower().strip(".,:;!?")
        if re.search(r"\d", w) or k in ZAHLWOERTER or k in EINHEITEN or k in ZEITPUNKTE:
            return True
    return False


def stamm(wort):
    w = wort.lower().strip(".,:;!?\"'„“”")
    return w[:5] if len(w) > 5 else w


def inhaltswoerter(text):
    return {stamm(w) for w in woerter(text)
            if len(w) >= 4 and w.lower() not in STOPPWOERTER and not w.lower().startswith("platzhalter")}


def zeilen_zerlegen(roh, wps):
    beats = []
    for zeile in roh.splitlines():
        z = zeile.strip()
        if not z or z.startswith("#"):
            continue
        dauer_fest = None
        m = DAUER_RE.match(z)
        if m:
            dauer_fest = float(m.group(1).replace(",", "."))
            z = z[m.end():]
        label = ""
        m = LABEL_RE.match(z)
        if m:
            label = m.group(1).strip()
            z = z[m.end():]
            m = DAUER_RE.match(z)
            if m and dauer_fest is None:
                dauer_fest = float(m.group(1).replace(",", "."))
                z = z[m.end():]
        ohne_sprache = label == "TEXT"
        regie = REGIE_RE.findall(z)
        gesprochen = REGIE_RE.sub(" ", z).strip()

        if ohne_sprache or dauer_fest is not None:
            beats.append(dict(roh=z, label=label, gesprochen="" if ohne_sprache else gesprochen,
                              bildtext=gesprochen if ohne_sprache else "", regie=bool(regie),
                              fest=dauer_fest, geteilt=False))
            continue

        n = len(woerter(gesprochen))
        if n / wps <= BEAT_GRENZE * 1.5:
            beats.append(dict(roh=z, label=label, gesprochen=gesprochen, bildtext="",
                              regie=bool(regie), fest=None, geteilt=False))
            continue
        teile = [t.strip() for t in SATZ_RE.findall(gesprochen) if t.strip()]
        puffer, erster = "", True
        for teil in teile:
            kandidat = (puffer + " " + teil).strip()
            if puffer and len(woerter(kandidat)) / wps > BEAT_GRENZE:
                beats.append(dict(roh=puffer, label=label if erster else "", gesprochen=puffer,
                                  bildtext="", regie=bool(regie) and erster, fest=None, geteilt=True))
                erster = False
                puffer = teil
            else:
                puffer = kandidat
        if puffer:
            beats.append(dict(roh=puffer, label=label if erster else "", gesprochen=puffer,
                              bildtext="", regie=bool(regie) and erster, fest=None, geteilt=True))
    return beats


def analysiere(roh, wpm=150.0, ziel=None):
    wps = wpm / 60.0
    beats = zeilen_zerlegen(roh, wps)
    if not beats:
        return None

    uhr = 0.0
    zeilen = []
    for i, b in enumerate(beats, 1):
        n = len(woerter(b["gesprochen"]))
        if b["fest"] is not None:
            dauer, art = b["fest"], "fest"
        elif b["bildtext"]:
            nb = len(woerter(b["bildtext"]))
            dauer, art = max(1.5, nb * 0.6), "Text im Bild"
        else:
            dauer, art = n / wps, "gesprochen"
        zeilen.append(dict(nr=i, start=round(uhr, 2), dauer=round(dauer, 2), woerter=n, art=art,
                           label=b["label"], text=b["roh"], bildtext=b["bildtext"],
                           konkret=ist_konkret(b["roh"], b["gesprochen"] or b["bildtext"], b["regie"]),
                           geteilt=b["geteilt"], hinweise=[]))
        uhr += dauer
    gesamt = uhr

    befunde = []

    # 1 Hook
    hook_zeilen = [z for z in zeilen if z["label"] == "HOOK"]
    if not hook_zeilen:
        hook_zeilen = [zeilen[0]]
        if not zeilen[0]["label"]:
            zeilen[0]["label"] = "HOOK"
    hook_ende = hook_zeilen[-1]["start"] + hook_zeilen[-1]["dauer"]
    if hook_ende > HOOK_GRENZE:
        hook_zeilen[-1]["hinweise"].append(f"Hook endet bei {komma(hook_ende)} s")
        zu_viel = int((hook_ende - HOOK_GRENZE) * wps + 0.999)
        befunde.append(f"Hook zu lang: endet bei {komma(hook_ende)} s statt spätestens bei 3 s. "
                       f"Etwa {zu_viel} Wörter streichen oder den Rest in den nächsten Beat schieben.")
    if FUELL_RE.search(hook_zeilen[0]["text"]):
        befunde.append("Füll-Einstieg: Begrüßung, Vorrede oder „Stopp“ am Anfang. Streichen und mit dem Satz "
                       "beginnen, der sonst erst in Sekunde sechs käme.")
    if not any(z["konkret"] for z in hook_zeilen):
        befunde.append("Hook ohne Konkretes: keine Zahl, keine Zeit, kein Zitat, keine Bildanweisung. "
                       "Hooks ohne etwas Prüfbares werden weggewischt.")

    # 2 Einstellung zu lang
    lange = []
    for z in zeilen:
        if z["dauer"] > BEAT_GRENZE:
            z["hinweise"].append(f"{komma(z['dauer'])} s auf einer Einstellung")
            lange.append(z["nr"])
    if lange:
        befunde.append(f"Einstellung über 4 s ohne Wechsel bei Beat {', '.join(map(str, lange))}. "
                       "Zeile teilen oder innerhalb der Zeile das Bild wechseln (Schnitt, neue Einstellung, "
                       "Text im Bild). Ein stehendes Bild ist die Stelle, an der Leute gehen.")

    # 3 Leerlauf
    lauf, beginn = 0, None
    for z in zeilen:
        if not z["konkret"]:
            lauf += 1
            beginn = beginn if beginn is not None else z["nr"]
            if lauf == LEERLAUF:
                befunde.append(f"Abschnitt ohne Konkretes: Beat {beginn} bis {z['nr']}. In einen davon eine Zahl, "
                               "ein Beispiel, ein wörtliches Zitat oder eine Bildanweisung einbauen.")
        else:
            lauf, beginn = 0, None

    # 4 Loop
    anfang = set()
    for z in hook_zeilen:
        anfang |= inhaltswoerter(z["text"])
    loop_kandidaten = [z for z in zeilen if z["label"] == "LOOP"] or zeilen[-2:]
    ende = set()
    for z in loop_kandidaten:
        if z["nr"] > hook_zeilen[-1]["nr"]:
            ende |= inhaltswoerter(z["text"])
    gemeinsam = sorted(anfang & ende)
    loop = bool(gemeinsam)
    loop_im_bild = any(z["label"] == "LOOP" and "(" in z["text"] for z in zeilen)
    if loop:
        echo = ", ".join(gemeinsam[:3])
        notiz_loop = f"Loop vorhanden: das Ende greift „{echo}…“ aus dem Hook auf."
    elif loop_im_bild:
        loop = True
        notiz_loop = "Loop im Bild angegeben (LOOP mit Bildanweisung). Nicht geprüft, im Schnitt ansehen."
    else:
        befunde.append("Kein Loop: Das Ende greift kein Wort aus dem Hook auf. Den letzten Satz so bauen, "
                       "dass er zurück zum ersten führt. Ein zweiter Durchlauf ist geschenkte Watch Time.")
        notiz_loop = None

    # 5 Länge
    notiz_laenge = None
    if ziel:
        abweichung = gesamt - ziel
        if abs(abweichung) <= ziel * TOLERANZ:
            notiz_laenge = f"Länge passt: {komma(gesamt)} s bei Ziel {komma(ziel, 0)} s."
        elif abweichung > 0:
            befunde.append(f"{komma(abweichung)} s über dem Ziel von {komma(ziel, 0)} s. "
                           f"Etwa {int(abweichung * wps)} Wörter streichen.")
        else:
            befunde.append(f"{komma(-abweichung)} s unter dem Ziel von {komma(ziel, 0)} s. "
                           "Entweder etwas Konkretes ergänzen oder bewusst kurz drehen. Kurz ist meist richtig.")

    return dict(wpm=wpm, ziel=ziel, gesamt_sekunden=round(gesamt, 2),
                gesamt_woerter=sum(z["woerter"] for z in zeilen), beats=zeilen,
                hook_ende=round(hook_ende, 2), loop=loop, befunde=befunde,
                notizen=[n for n in (notiz_loop, notiz_laenge) if n])


def zeige(a):
    kopf = (f"BEAT-SHEET · {a['gesamt_woerter']} Wörter gesprochen · ca. {komma(a['gesamt_sekunden'])} s "
            f"bei {komma(a['wpm'], 0)} Wörtern pro Minute"
            + (f" · Ziel {komma(a['ziel'], 0)} s" if a["ziel"] else ""))
    breite = max(len(kopf), 74)
    print("\n" + kopf)
    print("=" * breite)
    for z in a["beats"]:
        label = f"{z['label']:<9}" if z["label"] else " " * 9
        art = "" if z["art"] == "gesprochen" else f"[{z['art']}] "
        print(f"  {zeitmarke(z['start'])}  {komma(z['dauer']):>4} s  {label}{art}{z['text']}")
        for h in z["hinweise"]:
            print(f"  {'':>6}  {'':>6}  {'':<9}^ {h}")
    print("-" * breite)
    if a["befunde"]:
        print("Befunde:")
        for b in a["befunde"]:
            print(f"  - {b}")
    else:
        print("Befunde: keine.")
    for n in a["notizen"]:
        print(f"  {n}")
    if not a["ziel"]:
        print("  Ohne --ziel keine Prüfung der Länge.")
    print("  Zeiten sind aus der Wortzahl geschätzt. Einmal mitstoppen und das Tempo in stimme.md eintragen.\n")


def main():
    ap = argparse.ArgumentParser(description="Beat-Sheet mit Zeitmarken für ein Reel-Skript.")
    ap.add_argument("datei", nargs="?", default="-", help="Skriptdatei, oder - für Eingabe")
    ap.add_argument("--wpm", type=float, default=150.0,
                    help="Sprechtempo in Wörtern pro Minute (Standard 150, besser der Wert aus stimme.md)")
    ap.add_argument("--ziel", type=float, help="Ziellänge in Sekunden")
    ap.add_argument("--json", action="store_true", help="Ausgabe als JSON")
    args = ap.parse_args()

    try:
        roh = sys.stdin.read() if args.datei == "-" else open(args.datei, encoding="utf-8").read()
    except OSError as e:
        print(f"Datei nicht lesbar: {e}", file=sys.stderr)
        sys.exit(2)
    a = analysiere(roh, wpm=args.wpm, ziel=args.ziel)
    if not a:
        print("Leeres Skript. Eine Zeile pro Beat.", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        zeige(a)


if __name__ == "__main__":
    main()
