#!/usr/bin/env python3
"""Rechnet Median und Ausreißer-Faktor für Instagram-Beiträge.

    python3 faktor.py beitraege.csv
    python3 faktor.py instagram/auswertung.md
    python3 faktor.py daten.csv --spalte Likes --seit 2026-09-01 --md
    python3 faktor.py instagram/auswertung.md --pro Sends --pro Saves
    python3 faktor.py daten.csv --spalte Likes --nur Karussell,Bild

Eingabe: eine CSV-Datei (Komma, Semikolon oder Tab) oder eine Markdown-Datei mit
einer Tabelle. Gebraucht wird eine Spalte mit einer Zahl pro Beitrag, z. B.
Reichweite, Aufrufe oder Likes. Gibt es eine Spalte Account, rechnet das Skript
den Median für jeden Account getrennt. Gibt es eine Spalte Datum, lässt es
Beiträge weg, die jünger als drei Tage sind (Instagram-Wissen W1.7).

Faktor = Wert des Beitrags geteilt durch den Median der Gruppe (W9).
Ab 3-fach ein Ausreißer nach oben, unter 1,5-fach ein normaler Tag.

Nur Standardbibliothek. Liest nur, schreibt nichts.
"""
import argparse
import csv
import datetime as dt
import io
import re
import statistics
import sys
from pathlib import Path

WERT_SPALTEN = ("reichweite", "reach", "aufrufe", "views", "plays", "wiedergaben",
                "impressionen", "likes", "gefällt mir")
ID_SPALTEN = ("id", "nr", "link", "url", "beitrag", "shortcode", "code")
ACCOUNT_SPALTEN = ("account", "konto", "handle", "accountname", "owner")
DATUM_SPALTEN = ("datum", "date", "veröffentlicht", "timestamp", "zeit")
HOOK_SPALTEN = ("hook", "hook-text", "erste zeile", "caption_anfang", "caption")
FORMAT_SPALTEN = ("format", "typ", "type")

OBEN = 3.0      # W9: ab 3-fach ein Signal
NORMAL = 1.5    # W9: unter 1,5-fach ein normaler Tag
MINDEST = 5     # Faustregel: darunter ist der Median sehr zufällig


def komma(x, stellen=1):
    return f"{x:.{stellen}f}".replace(".", ",")


def tausend(x):
    return f"{int(round(x)):,}".replace(",", ".")


def zahl(text):
    """'12.400', '12,4 Tsd', '1,2 Mio', '3.1K', '850' -> float. Sonst None."""
    if text is None:
        return None
    t = str(text).strip().lower().replace(" ", " ")
    if not t or "{{" in t or t in ("-", "?", "k. a.", "n. v.", "versteckt"):
        return None
    faktor = 1
    for endung, f in (("mio", 1_000_000), ("m", 1_000_000), ("tsd", 1_000),
                      ("tausend", 1_000), ("k", 1_000)):
        if re.search(rf"\d\s*{endung}\.?$", t):
            faktor = f
            t = re.sub(rf"\s*{endung}\.?$", "", t)
            break
    t = re.sub(r"[^\d,.\-]", "", t)
    if not t or t.startswith("-"):
        return None          # negativ heißt bei Apify: Zahl versteckt
    if faktor > 1:
        t = t.replace(",", ".")
        if t.count(".") > 1:
            return None
    else:
        if re.fullmatch(r"\d{1,3}([.,]\d{3})+", t):
            t = re.sub(r"[.,]", "", t)      # 12.400 oder 12,400 = Tausender
        else:
            t = t.replace(",", ".")
    try:
        return float(t) * faktor
    except ValueError:
        return None


def datum(text):
    if not text:
        return None
    t = str(text).strip()
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        return dt.date(int(m[1]), int(m[2]), int(m[3]))
    m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{2,4})", t)
    if m:
        jahr = int(m[3]) + (2000 if len(m[3]) == 2 else 0)
        return dt.date(jahr, int(m[2]), int(m[1]))
    return None


def tabelle_aus_markdown(text):
    """Erste Markdown-Tabelle mit einer Wert-Spalte, als Liste von Dicts."""
    bloecke, aktuell = [], []
    for zeile in text.splitlines():
        if zeile.strip().startswith("|"):
            aktuell.append(zeile.strip())
        elif aktuell:
            bloecke.append(aktuell)
            aktuell = []
    if aktuell:
        bloecke.append(aktuell)
    for block in bloecke:
        zellen = [[z.strip() for z in b.strip("|").split("|")] for b in block]
        kopf = zellen[0]
        if not any(k.lower() in WERT_SPALTEN for k in kopf):
            continue
        reihen = [r for r in zellen[1:] if not all(re.fullmatch(r":?-+:?", z or "-") for z in r)]
        return kopf, [dict(zip(kopf, r + [""] * (len(kopf) - len(r)))) for r in reihen]
    return None, []


def tabelle_aus_csv(text):
    probe = text[:2000]
    trenner = max(("\t", ";", ","), key=probe.count)
    leser = csv.DictReader(io.StringIO(text), delimiter=trenner)
    return leser.fieldnames or [], list(leser)


def finde(kopf, namen, gewuenscht=None):
    if gewuenscht:
        for k in kopf:
            if k.lower().strip() == gewuenscht.lower().strip():
                return k
        return None
    for n in namen:
        for k in kopf:
            if k.lower().strip() == n:
                return k
    return None


def einordnung(f):
    if f >= OBEN:
        return "Ausreißer nach oben"
    if f >= NORMAL:
        return "besser als üblich"
    return "normaler Tag"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("datei", help="CSV- oder Markdown-Datei")
    ap.add_argument("--spalte", help="Spalte mit der Zahl, z. B. Reichweite, Aufrufe, Likes")
    ap.add_argument("--gruppe", help="Spalte, nach der getrennt gerechnet wird (Standard: Account, falls da)")
    ap.add_argument("--seit", help="nur Beiträge ab diesem Datum (JJJJ-MM-TT)")
    ap.add_argument("--heute", help="Stichtag für die Drei-Tage-Regel (JJJJ-MM-TT), Standard: heute")
    ap.add_argument("--pro", action="append", default=[], metavar="SPALTE",
                    help="zusätzlich SPALTE je 1.000 der Kennzahl, z. B. --pro Sends (mehrfach möglich)")
    ap.add_argument("--nur", help="nur diese Formate, z. B. Reel oder Karussell,Bild (Spalte Format)")
    ap.add_argument("--md", action="store_true", help="Ergebnis zusätzlich als Markdown-Tabelle")
    a = ap.parse_args()

    pfad = Path(a.datei)
    if not pfad.exists():
        sys.exit(f"Datei nicht gefunden: {pfad}")
    text = pfad.read_text(encoding="utf-8-sig")
    if pfad.suffix.lower() in (".md", ".markdown", ".txt") and "|" in text:
        kopf, reihen = tabelle_aus_markdown(text)
    else:
        kopf, reihen = tabelle_aus_csv(text)
    if not kopf:
        sys.exit("Keine Tabelle mit einer Spalte wie Reichweite, Aufrufe oder Likes gefunden.")

    wert_sp = finde(kopf, WERT_SPALTEN, a.spalte)
    if not wert_sp:
        sys.exit(f"Spalte „{a.spalte or 'Reichweite/Aufrufe/Likes'}“ nicht gefunden. "
                 f"Vorhanden: {', '.join(kopf)}")
    id_sp = finde(kopf, ID_SPALTEN)
    acc_sp = finde(kopf, ACCOUNT_SPALTEN, a.gruppe)
    if a.gruppe and not acc_sp:
        sys.exit(f"Spalte „{a.gruppe}“ für die Gruppen nicht gefunden.")
    dat_sp = finde(kopf, DATUM_SPALTEN)
    hook_sp = finde(kopf, HOOK_SPALTEN)
    fmt_sp = finde(kopf, FORMAT_SPALTEN)
    pro_sp = []
    for name in a.pro:
        sp = finde(kopf, (), name)
        if not sp:
            sys.exit(f"Spalte „{name}“ für --pro nicht gefunden. Vorhanden: {', '.join(kopf)}")
        pro_sp.append(sp)

    heute = datum(a.heute) if a.heute else dt.date.today()
    seit = datum(a.seit) if a.seit else None
    grenze = heute - dt.timedelta(days=3)

    nur = {f.strip().lower() for f in a.nur.split(",")} if a.nur else None
    if nur and not fmt_sp:
        sys.exit("--nur braucht eine Spalte Format.")
    gruppen, ohne_wert, zu_jung, zu_alt, anderes_format = {}, [], [], 0, 0
    for i, r in enumerate(reihen, 1):
        name = (r.get(id_sp) or "").strip() if id_sp else ""
        if name.startswith("http"):
            name = name.rstrip("/").rsplit("/", 1)[-1]      # Link kürzen auf den Code
        name = name or f"Zeile {i}"
        if nur and (r.get(fmt_sp) or "").strip().lower() not in nur:
            anderes_format += 1
            continue
        w = zahl(r.get(wert_sp))
        d = datum(r.get(dat_sp)) if dat_sp else None
        if d and seit and d < seit:
            zu_alt += 1
            continue
        if d and d > grenze:
            zu_jung.append(f"{name} ({d:%d.%m.})")
            continue
        if w is None:
            ohne_wert.append(name)
            continue
        g = (r.get(acc_sp) or "").strip() if acc_sp else "alle Beiträge"
        gruppen.setdefault(g or "ohne Account", []).append({
            "name": name, "wert": w, "datum": d,
            "hook": (r.get(hook_sp) or "").strip() if hook_sp else "",
            "format": (r.get(fmt_sp) or "").strip() if fmt_sp else "",
            "pro": {sp: zahl(r.get(sp)) for sp in pro_sp},
        })

    if not gruppen:
        print(f"Keine Beiträge zum Rechnen in „{wert_sp}“.")
        print(f"  ohne Zahl oder versteckt: {len(ohne_wert)} · jünger als 3 Tage: {len(zu_jung)}"
              f" · anderes Format: {anderes_format} · vor dem Startdatum: {zu_alt}")
        sys.exit(1)

    print(f"\nAUSREISSER-FAKTOR · Kennzahl: {wert_sp} · Stichtag {heute:%d.%m.%Y}"
          + (f" · nur {a.nur}" if nur else ""))
    print("Faktor = Wert geteilt durch den Median der Gruppe. Ab 3-fach Ausreißer, unter 1,5-fach normaler Tag.")
    md = []
    for g, posts in gruppen.items():
        med = statistics.median(p["wert"] for p in posts)
        print("\n" + "=" * 72)
        print(f"{g}: {len(posts)} Beiträge · Median {tausend(med)}")
        if len(posts) < MINDEST:
            print(f"  Hinweis: Nur {len(posts)} Beiträge. Der Median ist damit sehr zufällig, "
                  "Ergebnisse nur als Tendenz lesen.")
        if med == 0:
            print("  Median ist 0, Faktor nicht berechenbar.")
            continue
        for p in posts:
            p["faktor"] = p["wert"] / med
        posts.sort(key=lambda p: -p["faktor"])
        for p in posts:
            stern = "  <<" if p["faktor"] >= OBEN else ""
            zusatz = f" · {p['format']}" if p["format"] else ""
            print(f"  {komma(p['faktor']):>6}-fach  {tausend(p['wert']):>10}  {p['name'][:34]}{zusatz}{stern}")
            quoten = [f"{sp} {komma(p['pro'][sp] / p['wert'] * 1000)} je 1.000"
                      for sp in pro_sp if p["pro"][sp] is not None and p["wert"]]
            if quoten:
                print("               " + " · ".join(quoten))
            if p["hook"]:
                print(f"               „{p['hook'][:90]}“")
            md.append(f"| {g} | {p['name']} | {tausend(p['wert'])} | {komma(p['faktor'])} | {einordnung(p['faktor'])} |")
        oben = [p for p in posts if p["faktor"] >= OBEN]
        unten = posts[-3:] if len(posts) >= 6 else posts[-1:]
        print(f"  Ausreißer nach oben (ab 3-fach): {len(oben)}"
              + (f" · {', '.join(p['name'] for p in oben)}" if oben else ""))
        print(f"  Schwächste: {', '.join(p['name'] + ' ' + komma(p['faktor']) + '-fach' for p in unten)}")
        for sp in pro_sp:
            q = [p["pro"][sp] / p["wert"] * 1000 for p in posts if p["pro"][sp] is not None and p["wert"]]
            if q:
                print(f"  Median {sp} je 1.000 {wert_sp}: {komma(statistics.median(q))} (aus {len(q)} Beiträgen)")
        if len(oben) == 1:
            print("  Nur ein Ausreißer: noch kein Muster. Ein Muster braucht mindestens zwei Beiträge.")

    print("\n" + "-" * 72)
    if zu_jung:
        print(f"Nicht bewertet, jünger als 3 Tage (W1.7): {', '.join(zu_jung)}")
    if ohne_wert:
        print(f"Ohne Zahl in „{wert_sp}“, übersprungen: {len(ohne_wert)} ({', '.join(ohne_wert[:8])}"
              + (" …" if len(ohne_wert) > 8 else "") + ")")
    if zu_alt:
        print(f"Vor dem Startdatum, nicht gezählt: {zu_alt}")
    if anderes_format:
        print(f"Anderes Format, nicht gezählt: {anderes_format}")
    if md and a.md:
        print("\n| Gruppe | Beitrag | " + wert_sp + " | Faktor | Einordnung |")
        print("|---|---|---|---|---|")
        print("\n".join(md))
    print()


if __name__ == "__main__":
    main()
