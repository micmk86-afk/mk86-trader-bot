"""XTB overnight financing rates, read automatically from XTB's public PDF tables (pomysł: koszty z tabel XTB).

Weekly (GitHub Actions, full internet) it downloads the tables, reads every row "SYMBOL  long%  short%", stores
xtb/koszty.json (public data, no personal amounts) and, when rates moved noticeably, sends one message.
python3 xtb/koszty.py [plik.pdf ...]      # without files: download from xtb.com
"""
import datetime as dt, json, os, re, subprocess, sys, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PLIK = os.path.join(HERE, "koszty.json")
ADRESY = ["https://www.xtb.com/pl/swaps-pl.pdf"]
WIERSZ = re.compile(r"^\s*([A-Z0-9][A-Za-z0-9._&+\-]{1,24})\s+(-?\d+\.\d+)%\s+(-?\d+\.\d+)%")
OD = re.compile(r"obowiązując\w*\s+od\s*(\d{2}\.\d{2}\.\d{4})", re.S)
WAZNE = {"US500": "US500 (S&P 500)", "DE40": "DE40 (DAX)", "US100": "US100 (Nasdaq)", "W20": "W20 (WIG20)",
         "AAPL.US": "Apple (CFD)", "NVDA.US": "Nvidia (CFD)"}


def tekst_pdf(sciezka):
    return subprocess.run(["pdftotext", "-layout", sciezka, "-"], capture_output=True, text=True, check=True).stdout


def czytaj(tekst):
    """{symbol: {"dlugie": daily %, "krotkie": daily %}} and the 'in force from' date."""
    stawki = {}
    for linia in tekst.splitlines():
        m = WIERSZ.match(linia)
        if m:
            stawki[m.group(1)] = {"dlugie": float(m.group(2)), "krotkie": float(m.group(3))}
    m = OD.search(tekst)
    return stawki, (dt.datetime.strptime(m.group(1), "%d.%m.%Y").date().isoformat() if m else None)


def pobierz():
    out = []
    for u in ADRESY:
        try:
            p = os.path.join(tempfile.mkdtemp(), "t.pdf")
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            open(p, "wb").write(urllib.request.urlopen(req, timeout=60).read())
            out.append(p)
        except Exception as e:
            print("XTB: nie pobrano %s (%s)" % (u, type(e).__name__))
    return out


def rocznie(dzienna_proc):
    return dzienna_proc * 365   # charged every calendar night


def zmiany(stare, nowe, prog=0.002):
    """Important instruments whose long rate moved by more than `prog` percentage points a day (≈0.7 pp a year)."""
    return [(s, stare[s]["dlugie"], nowe[s]["dlugie"]) for s in WAZNE
            if s in stare and s in nowe and abs(stare[s]["dlugie"] - nowe[s]["dlugie"]) > prog]


def tekst_raportu(w, zm=()):
    def pl(x, f="%.1f"):
        return (f % x).replace(".", ",")
    L = ["🌙 <b>Koszty trzymania CFD przez noc w XTB</b> (tabele od %s)" % (
        dt.date.fromisoformat(w["od"]).strftime("%d.%m.%Y") if w.get("od") else "?")]
    for s, nazwa in WAZNE.items():
        if s in w["stawki"]:
            d = w["stawki"][s]["dlugie"]
            L.append("• %s: %s%% dziennie ≈ %s%% rocznie (kupno)" % (nazwa, pl(d, "%.4f"), pl(rocznie(d))))
    for s, a, b in zm:
        L.append("↕️ %s: było %s%%, jest %s%% rocznie" % (WAZNE[s], pl(rocznie(a)), pl(rocznie(b))))
    L.append("<i>W ciągu dnia (jak nasze ORB) tego kosztu nie ma. Na lata tylko ETF-y w IKE.</i>")
    return "\n".join(L)


def stawka(symbol, domyslna=None):
    """Daily long rate as a fraction (e.g. 0.0002411), or `domyslna` when the table lacks the symbol."""
    try:
        return -json.load(open(PLIK))["stawki"][symbol]["dlugie"] / 100
    except Exception:
        return domyslna


def stopy_bazowe():
    """Latest SOFR and €STR (FRED, % a year); None if unreachable."""
    u = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=SOFR,ECBESTRVOLWGTTRMDMNRT"
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    sofr = estr = None
    for proba in range(3):   # FRED is sometimes slow from GitHub
        try:
            tekst = urllib.request.urlopen(req, timeout=90).read().decode()
            break
        except Exception:
            if proba == 2:
                raise
            import time; time.sleep(20)
    for linia in tekst.splitlines()[1:]:
        d, a, b = (linia.split(",") + ["", ""])[:3]
        sofr = float(a) if a.strip() not in ("", ".") else sofr
        estr = float(b) if b.strip() not in ("", ".") else estr
    return sofr, estr


def sprawdz_wzor(stawki, sofr, estr, tol=0.0006):
    """Compare XTB's table with its own formula (base rate + markup, 360-day year); list of mismatches."""
    wzory = [("AAPL.US", "dlugie", -(sofr + 4.5) / 360), ("AAPL.US", "krotkie", min(0, -(4.5 - sofr) / 360)),
             ("US500", "dlugie", -(sofr + 4.0) / 360), ("DE40", "dlugie", -(estr + 4.0) / 360),
             ("DE40", "krotkie", min(0, (estr - 4.0) / 360))]
    return [(s, k, w, stawki[s][k]) for s, k, w in wzory if s in stawki and abs(stawki[s][k] - w) > tol]


def main(pliki=None):
    stawki, od = {}, None
    for p in pliki or pobierz():
        s, o = czytaj(tekst_pdf(p))
        stawki.update(s)
        od = max(filter(None, [od, o])) if (od or o) else None
    if len(stawki) < 20:
        raise SystemExit("XTB: za mało stawek w tabeli (%d), format się zmienił?" % len(stawki))
    stare = json.load(open(PLIK)) if os.path.exists(PLIK) else None
    razem = dict(stare["stawki"]) if stare else {}   # keep rows of a table that was not downloaded this time
    razem.update(stawki)
    w = {"od": max(filter(None, [od, stare and stare.get("od")])) if (od or stare) else None,
         "pobrano": dt.date.today().isoformat(), "stawki": razem}
    json.dump(w, open(PLIK, "w"), indent=0, sort_keys=True)
    zm = zmiany(stare["stawki"], stawki) if stare else []
    print("XTB: %d stawek (nowych z tabel: %d), od %s, zmian ważnych: %d" % (len(razem), len(stawki), w["od"], len(zm)))
    try:   # automatic check: does the table match XTB's own formula with today's central-bank rates?
        sofr, estr = stopy_bazowe()
        zle = sprawdz_wzor(razem, sofr, estr) if sofr and estr else []
        print("XTB: wzór sprawdzony (SOFR %s, €STR %s), niezgodności: %d" % (sofr, estr, len(zle)))
        if zle and "--bez-wiadomosci" not in sys.argv:
            sys.path.insert(0, ROOT)
            import notify
            notify.send("🔎 Stawki XTB nie pasują do ich wzoru: " + "; ".join(
                "%s %s: tabela %.5f%%, wzór %.5f%%" % (a, b, t, wz) for a, b, wz, t in zle) +
                ". Możliwe, że XTB zmieniło marżę albo tabela jest nieaktualna.")
    except Exception as e:
        print("XTB: wzoru nie sprawdzono (%s)" % type(e).__name__)
    if zm and "--bez-wiadomosci" not in sys.argv:
        sys.path.insert(0, ROOT)
        import notify
        notify.send(tekst_raportu(w, zm), html=True)
    return w


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if not a.startswith("--")] or None)
