#!/usr/bin/env python3
"""
hookscore.py: bewertet deutsche Hook-Kandidaten und sortiert sie als Rangliste.

Fünf Kriterien, jedes von 0 bis 100:

  LÄNGE      passt der Hook auf seinen Träger (Sekunden, Wörter oder Zeichen)
  KONKRET    steckt etwas Prüfbares drin: Zahl, Zeit, Ort, Preis, wörtliches Zitat
  EINSATZ    steht etwas auf dem Spiel: Fehler, Verlust, Widerspruch, Gegensatz
  VORNE      steht das Interessante am Anfang statt hinter einer Einleitung
  ANSPRACHE  wird jemand angesprochen, und passt die Ansprache zu stimme.md

Dazu typische Fehler, die je 15 Punkte kosten: Begrüßung, „Stopp, scroll nicht
weiter“, Vorrede („In diesem Video zeige ich dir“), vage Frage („Wusstest du …“),
Floskeln, abstrakter Kontrast („Es geht nicht um X, sondern um Y“),
Gedankenstriche, Hashtags und Emojis.

Was der Score kann: schwache Hooks erkennen. Was er nicht kann: vorhersagen,
welcher von zwei guten Hooks besser läuft. Das entscheiden Bild, Stimme, Schnitt
und Publikum. Am Ende zählen die Zahlen in auswertung.md.

Grenze: Namen erkennt das Skript nicht, weil im Deutschen alle Nomen groß
geschrieben werden. Ein Hook mit Namen kann bei KONKRET also besser sein, als
der Wert sagt.

Aufruf
  python3 hookscore.py hooks.txt                   eine Zeile pro Hook, Rangliste
  python3 hookscore.py --hook "Ein einzelner Hook"  Einzelbewertung mit Details
  python3 hookscore.py hooks.txt --traeger bild    Text im Bild oder Folie 1
  python3 hookscore.py hooks.txt --traeger caption erste Zeile der Caption
  python3 hookscore.py hooks.txt --wpm 170         eigenes Sprechtempo
  python3 hookscore.py hooks.txt --ansprache sie   Account siezt
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys

BUCHSTABEN = "A-Za-zÄÖÜäöüß"
WORT_RE = re.compile(r"[" + BUCHSTABEN + r"0-9€%{}]+(?:[-'’.,:][" + BUCHSTABEN + r"0-9]+)*")

ZAHL_RE = re.compile(r"\d")
ZAHLWOERTER = {
    "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
    "elf", "zwölf", "fünfzehn", "zwanzig", "dreißig", "vierzig", "fünfzig",
    "sechzig", "siebzig", "achtzig", "neunzig", "hundert", "tausend", "million",
    "millionen", "hälfte", "halbe", "halben", "doppelt", "doppelte", "zweimal",
    "dreimal", "viermal", "fünfmal", "zehnmal", "dutzend",
}
EINHEITEN = {
    "euro", "€", "cent", "prozent", "%", "sekunde", "sekunden", "minute",
    "minuten", "stunde", "stunden", "tag", "tage", "tagen", "woche", "wochen",
    "monat", "monate", "monaten", "jahr", "jahre", "jahren", "uhr", "km",
    "kilometer", "kilo", "meter",
}
ZEITPUNKTE = {
    "montag", "dienstag", "mittwoch", "donnerstag", "freitag", "samstag",
    "sonntag", "montagmorgen", "freitagabend", "januar", "februar", "märz",
    "april", "mai", "juni", "juli", "august", "september", "oktober",
    "november", "dezember", "gestern", "morgens", "abends", "silvester",
    "weihnachten", "ostern",
}
ZITAT_RE = re.compile(r"[„\"“»«‚‘][^„\"“»«]{3,}[“\"”«»‘’]")
PLATZHALTER_RE = re.compile(r"\{\{[^}]*\}\}")

EINSATZWOERTER = {
    "nie", "niemals", "niemand", "keiner", "keine", "kein", "keinen", "keinem",
    "nicht", "falsch", "fehler", "fehlern", "verloren", "verlieren", "verliert",
    "kostet", "gekostet", "kosten", "teuer", "umsonst", "gratis", "kostenlos",
    "aufgehört", "gekündigt", "gelöscht", "abgesagt", "abgesprungen", "statt",
    "anstatt", "aber", "nur", "ohne", "trotzdem", "noch", "schon", "eigentlich",
    "problem", "risiko", "warnung", "bereut", "mythos", "wahrheit", "heimlich",
    "verschwendet", "verschwendung", "gegen", "unterschied", "warum", "plötzlich",
    "verboten", "pleite", "erst", "letzte", "letzten", "schlimmste", "einzige",
    "zuletzt", "schief", "peinlich", "ehrlich", "zugeben",
    "versteckt", "vergessen", "vergisst", "übersehen", "unterschätzt",
    "fehlt", "fehlen", "fehlte", "verpasst", "verpassen", "nachzahlen", "zahlst",
    "ärger", "streit", "kaputt", "zerstört", "gescheitert", "abgelehnt",
}

SCHWACHE_ANFAENGE = [
    "also", "so", "okay", "ok", "ja", "ähm", "äh", "na", "heute", "ich wollte",
    "ich möchte", "ich will", "lass uns", "lasst uns", "es gibt", "das ist",
    "es ist", "viele", "jeder", "man", "in diesem", "in dem", "hier ist",
    "wie ihr", "wie du weißt", "kurz", "einfach", "eigentlich", "grundsätzlich",
]

DU_RE = re.compile(r"\b(du|dich|dir|dein|deine|deinen|deinem|deiner|deines|euch|euer|eure|euren)\b", re.IGNORECASE)
SIE_RE = re.compile(r"(?<!^)(?<![.!?]\s)\b(Sie|Ihnen|Ihr|Ihre|Ihren|Ihrem|Ihrer)\b")
SIE_START_RE = re.compile(r"^\s*(Sie|Ihnen|Ihre|Ihren|Ihrem|Ihrer)\b")
SIE_IMPERATIV_RE = re.compile(r"^\s*\w+en Sie\b")
ICH_RE = re.compile(r"\b(ich|mich|mir|mein|meine|meinen|meinem|meiner|wir|uns|unser|unsere|unseren)\b", re.IGNORECASE)
GRUPPE_RE = re.compile(r"^\s*(für alle,? die|an alle,? die|wer |wenn du|wenn sie|alle,? die)", re.IGNORECASE)
IMPERATIVE = {
    "hör", "lass", "mach", "spar", "schick", "speicher", "vergiss", "probier",
    "nimm", "schau", "frag", "rechne", "prüf", "streich", "teste", "zeig",
    "merk", "glaub", "kauf", "buch", "hol", "stell", "sag", "lies", "schreib",
}

FEHLER = [
    (re.compile(r"(?i)^\s*(hallo|hi|hey|moin|servus|grüß dich|guten (morgen|tag|abend)|herzlich willkommen|willkommen|hallöchen|na ihr)\b"),
     "Begrüßung am Anfang. Niemand scrollt, um begrüßt zu werden. Streichen und mit der Aussage anfangen."),
    (re.compile(r"(?i)(\b(stopp?|halt|warte)\b[,!.\s]*(scroll|nicht weiter)|nicht (weiter)?scrollen|scroll nicht|hör auf zu scrollen|weiterscrollen)"),
     "„Stopp, scroll nicht weiter“. Wer um Aufmerksamkeit bittet, hat sie noch nicht verdient."),
    (re.compile(r"(?i)(in diesem (video|reel|beitrag|post)|heute (zeige|erkläre|erzähle|spreche|geht es)|ich zeige (dir|euch|ihnen) (heute|jetzt)|in dem heutigen|lasst? uns (heute )?(über|mal)|ich möchte (dir|euch|ihnen)|ich will (dir|euch|ihnen) (heute|jetzt))"),
     "Vorrede. Das Video beginnt mit dem Satz, den du sonst erst in Sekunde sechs sagst."),
    (re.compile(r"(?i)(^\s*wusstest du|^\s*wussten sie|schon (mal|einmal|jemals) gefragt|^\s*kennst du das\s*\??\s*$)"),
     "Vage Frage. Sie öffnet keine Schleife. Eine konkrete Frage oder eine Aussage nehmen."),
    (re.compile(r"(?i)(in der heutigen zeit|heutzutage|ich freue mich|in einer welt, in der|tauchen wir ein|lass uns eintauchen|game.?changer|du wirst nicht glauben|das musst du wissen|ultimative)"),
     "Floskel. Kostet die wertvollsten Wörter."),
    (re.compile(r"(?i)es geht nicht (nur )?um .{1,50}?,? sondern"),
     "Abstrakter Kontrast „Es geht nicht um X, sondern um Y“. Passt auf jedes Thema und sagt nichts."),
    (re.compile("[\u2013\u2014]"),
     "Gedankenstrich. Mit Punkt, Komma oder Doppelpunkt anschließen."),
    (re.compile(r"(?:^|\s)#\w+"),
     "Hashtag im Hook. Hashtags gehören ans Ende der Caption."),
    (re.compile("[\U0001F300-\U0001FAFF☀-➿]"),
     "Emoji im Hook. Im Hook ist Platz für Wörter, nicht für Deko."),
]

KRITERIEN = ["LÄNGE", "KONKRET", "EINSATZ", "VORNE", "ANSPRACHE"]


def begrenzen(n):
    return max(0.0, min(100.0, n))


def woerter(text):
    ohne = PLATZHALTER_RE.sub(" platzhalter ", text)
    return WORT_RE.findall(ohne)


def klein(liste):
    return [w.lower().strip(".,:;!?'’") for w in liste]


def komma(zahl, stellen=1):
    return f"{zahl:.{stellen}f}".replace(".", ",")


def pruefe_laenge(text, traeger, wpm):
    w = woerter(text)
    n = len(w)
    zeichen = len(text.strip())
    sek = n / (wpm / 60.0)
    if traeger == "gesprochen":
        if n < 3:
            score = 100 - (3 - n) * 25
        elif sek <= 3.0:
            score = 100
        else:
            score = 100 - (sek - 3.0) * 25
        detail = (f"{n} Wörter, ca. {komma(sek)} s gesprochen bei {komma(wpm, 0)} Wörtern pro Minute "
                  f"(Ziel: höchstens 3 s)")
    elif traeger == "bild":
        if 2 <= n <= 6:
            score = 100
        elif n < 2:
            score = 60
        elif n <= 8:
            score = 80
        else:
            score = 80 - (n - 8) * 15
        detail = f"{n} Wörter im Bild (Ziel: höchstens 6, nie mehr als 8)"
    else:
        if 15 <= zeichen <= 50:
            score = 100
        elif zeichen < 15:
            score = 70
        elif zeichen <= 80:
            score = 85
        elif zeichen <= 125:
            score = 65
        else:
            score = 20
        detail = (f"{zeichen} Zeichen (Ziel: 25 bis 50, ab etwa 125 schneidet Instagram ab)")
    return begrenzen(score), detail


def konkrete_marker(text):
    gefunden = []
    w = woerter(text)
    for roh, k in zip(w, klein(w)):
        if ZAHL_RE.search(roh):
            gefunden.append(roh)
        elif k in ZAHLWOERTER or k in EINHEITEN or k in ZEITPUNKTE:
            gefunden.append(roh)
    if ZITAT_RE.search(text):
        gefunden.append("wörtliches Zitat")
    if PLATZHALTER_RE.search(text):
        gefunden.append("Platzhalter")
    return gefunden


def pruefe_konkret(text):
    marker = konkrete_marker(text)
    n = len(marker)
    score = {0: 15.0, 1: 75.0}.get(n, 100.0)
    if n == 0:
        detail = "nichts Prüfbares: keine Zahl, keine Zeit, kein Preis, kein Zitat"
    else:
        detail = f"{n} konkrete Angabe(n): {', '.join(marker[:4])}"
        if "Platzhalter" in marker:
            detail += " (Platzhalter erst füllen, dann neu prüfen)"
    return score, detail


def einsatz_marker(text):
    k = klein(woerter(text))
    treffer = sorted({x for x in k if x in EINSATZWOERTER})
    if "?" in text:
        treffer.append("Frage")
    if re.search(r"\d+\s*(€|euro)", text, re.IGNORECASE):
        treffer.append("Preis")
    return treffer


def pruefe_einsatz(text):
    treffer = einsatz_marker(text)
    n = len(treffer)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    if n == 0:
        detail = "nichts steht auf dem Spiel: kein Fehler, kein Verlust, kein Widerspruch"
    else:
        detail = f"{n} Spannungsmarker: {', '.join(treffer[:4])}"
    return score, detail


def pruefe_vorne(text):
    w = woerter(text)
    if not w:
        return 0.0, "leer"
    k = klein(w)
    anfang = " ".join(k[:3])
    abzug, schwach = 0, None
    for s in SCHWACHE_ANFAENGE:
        if anfang == s or anfang.startswith(s + " "):
            abzug, schwach = 30, s
            break
    if ZITAT_RE.match(text.strip()):
        pos = 0
    else:
        pos = None
        for i, (roh, x) in enumerate(zip(w, k)):
            if (x in EINSATZWOERTER or x in ZAHLWOERTER or x in EINHEITEN
                    or x in ZEITPUNKTE or ZAHL_RE.search(roh) or x == "platzhalter"):
                pos = i
                break
    if pos is None:
        basis, wo = 30.0, "kein starkes Wort im ganzen Satz"
    elif pos <= 3:
        basis, wo = 100.0, f"starkes Wort an Stelle {pos + 1}"
    elif pos <= 6:
        basis, wo = 70.0, f"starkes Wort an Stelle {pos + 1}, könnte weiter nach vorn"
    else:
        basis, wo = 40.0, f"starkes Wort erst an Stelle {pos + 1}, zu spät"
    if schwach:
        wo += f"; schwacher Anfang „{schwach}“"
    return begrenzen(basis - abzug), wo


def pruefe_ansprache(text, ansprache):
    w = klein(woerter(text))
    hat_du = bool(DU_RE.search(text))
    hat_sie = bool(SIE_RE.search(text) or SIE_IMPERATIV_RE.search(text)
                   or (ansprache == "sie" and SIE_START_RE.search(text)))
    if ansprache == "du" and hat_sie and not hat_du:
        return 40.0, "siezt, laut Einstellung duzt der Account (stimme.md prüfen)"
    if ansprache == "sie" and hat_du:
        return 40.0, "duzt, laut Einstellung siezt der Account (stimme.md prüfen)"
    if hat_du or hat_sie:
        return 100.0, "spricht die Zuschauerin direkt an"
    if GRUPPE_RE.search(text):
        return 85.0, "benennt die Gruppe, die gemeint ist"
    if w and w[0] in IMPERATIVE:
        return 90.0, f"beginnt mit Aufforderung („{w[0]}“)"
    if ICH_RE.search(text):
        return 70.0, "Ich oder Wir, niemand wird angesprochen"
    return 35.0, "dritte Person, niemand ist gemeint"


def bewerte(text, traeger="gesprochen", wpm=150.0, ansprache="du"):
    ergebnisse = {
        "LÄNGE": pruefe_laenge(text, traeger, wpm),
        "KONKRET": pruefe_konkret(text),
        "EINSATZ": pruefe_einsatz(text),
        "VORNE": pruefe_vorne(text),
        "ANSPRACHE": pruefe_ansprache(text, ansprache),
    }
    fehler = [msg for muster, msg in FEHLER if muster.search(text)]
    werte = [ergebnisse[k][0] for k in KRITERIEN]
    gesamt = statistics.mean(werte) * 0.6 + min(werte) * 0.4 - len(fehler) * 15
    gesamt = begrenzen(gesamt)
    if gesamt >= 70 and min(werte) >= 55 and not fehler:
        urteil = "stark"
    elif gesamt >= 50:
        urteil = "okay"
    else:
        urteil = "schwach"
    schwaechstes = min(KRITERIEN, key=lambda k: ergebnisse[k][0])
    return {
        "hook": text.strip(),
        "score": round(gesamt, 1),
        "urteil": urteil,
        "schwaechstes": schwaechstes,
        "kriterien": {k: {"wert": round(v[0], 1), "detail": v[1]} for k, v in ergebnisse.items()},
        "fehler": fehler,
        "platzhalter": bool(PLATZHALTER_RE.search(text)),
    }


def balken(wert, breite=20):
    voll = round(wert / 100 * breite)
    return "#" * voll + "." * (breite - voll)


HINWEIS = ("Der Score erkennt schwache Hooks. Welcher von zwei guten gewinnt, sagt er nicht voraus. "
           "Das zeigen erst deine Zahlen.")


def kopf(traeger, wpm, ansprache):
    t = {"gesprochen": "gesprochen", "bild": "Text im Bild", "caption": "erste Zeile der Caption"}[traeger]
    zusatz = f" · {komma(wpm, 0)} Wörter pro Minute" if traeger == "gesprochen" else ""
    return f"Träger: {t}{zusatz} · Ansprache: {ansprache}"


def zeige_einzeln(r, traeger, wpm, ansprache):
    print("\nHOOK-BEWERTUNG")
    print(kopf(traeger, wpm, ansprache))
    print("=" * 70)
    print(f"  „{r['hook']}“\n")
    for k in KRITERIEN:
        c = r["kriterien"][k]
        print(f"  {k:<10} {balken(c['wert'])} {c['wert']:5.0f}")
        print(f"  {'':<10} {c['detail']}")
    print("-" * 70)
    print(f"  {'GESAMT':<10} {balken(r['score'])} {r['score']:5.0f}   {r['urteil']}")
    for f in r["fehler"]:
        print(f"\n  FEHLER  {f}")
    if r["urteil"] != "stark":
        print(f"\n  Schwächstes Kriterium: {r['schwaechstes']}. Das zuerst verbessern und neu prüfen.")
    if r["platzhalter"]:
        print("\n  Platzhalter offen. Erst mit echtem Material füllen.")
    print(f"\n  {HINWEIS}\n")


def zeige_rangliste(liste, traeger, wpm, ansprache):
    print("\nHOOK-RANGLISTE")
    print(kopf(traeger, wpm, ansprache))
    print("=" * 78)
    for i, r in enumerate(liste, 1):
        hook = r["hook"] if len(r["hook"]) <= 60 else r["hook"][:57] + "..."
        print(f"{i:>2}.  {r['score']:3.0f}  {r['urteil']:<8} „{hook}“")
        c = r["kriterien"][r["schwaechstes"]]
        print(f"           schwächstes Kriterium: {r['schwaechstes']} ({c['wert']:.0f}), {c['detail']}")
        for f in r["fehler"]:
            print(f"           Fehler: {f}")
        if r["platzhalter"]:
            print("           Platzhalter offen")
    print("-" * 78)
    if liste and liste[0]["score"] < 50:
        print("Der beste liegt unter 50. Keiner davon ist schon der Hook: Muster oder Inhalt wechseln.")
    print(HINWEIS + "\n")


def zeilen_lesen(roh):
    zeilen = []
    for z in roh.splitlines():
        z = z.strip()
        if not z or z.startswith("//"):
            continue
        z = re.sub(r"^(?:[-*•]\s+|\d+[.)]\s+|[A-Z][:.)]\s+)", "", z)
        if z:
            zeilen.append(z)
    return zeilen


def main():
    ap = argparse.ArgumentParser(description="Bewertet deutsche Hook-Kandidaten.")
    ap.add_argument("datei", nargs="?", default="-", help="Textdatei, eine Zeile pro Hook, oder - für Eingabe")
    ap.add_argument("--hook", help="einen einzelnen Hook bewerten")
    ap.add_argument("--traeger", choices=["gesprochen", "bild", "caption"], default="gesprochen",
                    help="wo der Hook steht (Standard: gesprochen)")
    ap.add_argument("--wpm", type=float, default=150.0,
                    help="Sprechtempo in Wörtern pro Minute (Standard 150, besser der Wert aus stimme.md)")
    ap.add_argument("--ansprache", choices=["du", "sie"], default="du",
                    help="Ansprache laut stimme.md (Standard: du)")
    ap.add_argument("--json", action="store_true", help="Ausgabe als JSON")
    args = ap.parse_args()

    if args.hook:
        zeilen = [args.hook.strip()]
    else:
        try:
            roh = sys.stdin.read() if args.datei == "-" else open(args.datei, encoding="utf-8").read()
        except OSError as e:
            print(f"Datei nicht lesbar: {e}", file=sys.stderr)
            sys.exit(2)
        zeilen = zeilen_lesen(roh)
    if not zeilen:
        print("Keine Hooks gefunden. Eine Zeile pro Hook.", file=sys.stderr)
        sys.exit(2)

    ergebnisse = [bewerte(z, args.traeger, args.wpm, args.ansprache) for z in zeilen]
    ergebnisse.sort(key=lambda r: -r["score"])

    if args.json:
        print(json.dumps(ergebnisse if len(ergebnisse) > 1 else ergebnisse[0], indent=2, ensure_ascii=False))
    elif len(ergebnisse) == 1:
        zeige_einzeln(ergebnisse[0], args.traeger, args.wpm, args.ansprache)
    else:
        zeige_rangliste(ergebnisse, args.traeger, args.wpm, args.ansprache)


if __name__ == "__main__":
    main()
