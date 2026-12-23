"""Niespodzianki w spółkach z GPW: czy po dużym skoku kurs ciągnie dalej? Reguły: raporty/REGULA.md.
python3 raporty/test.py  →  raporty/WYNIKI.md"""
import datetime as dt, json, os, random, statistics as st, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SPOLKI = ["PKO", "PEO", "PZU", "KGH", "PKN", "CDR", "ALE", "DNP", "LPP", "KTY", "OPL", "CPS", "SPL", "MBK", "JSW",
          "KRU", "ACP", "PGE", "TPE", "BDX", "PCO", "MIL", "ALR", "ENA", "XTB", "BHW", "EUR", "VRG", "ATT", "TEN",
          "ING", "ASB"]
PROG, OKNO, KOSZT, ODSTEP = 0.05, 20, 0.004, 20


def dzienne(sym):
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/%s.WA?period1=946684800&period2=%d&interval=1d"
           % (sym, time.time() + 86400))   # range=max silently returns monthly bars
    for i in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=30).read())["chart"]["result"][0]
            adj = d["indicators"]["adjclose"][0]["adjclose"]
            out = {}
            for t, p in zip(d["timestamp"], adj):
                if p:
                    out[dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date().isoformat()] = p
            return out
        except Exception:
            time.sleep(2 + i)
    return {}


def boot(rows, n=4000, seed=9):
    """95% interval of the mean, drawing whole months (events in one month share the market)."""
    by = {}
    for ym, v in rows:
        by.setdefault(ym, []).append(v)
    ks = list(by)
    if len(ks) < 5:
        return None, None
    rnd = random.Random(seed); ms = []
    for _ in range(n):
        pick = [by[rnd.choice(ks)] for _ in ks]
        ms.append(sum(map(sum, pick)) / sum(map(len, pick)))
    ms.sort()
    return ms[int(.025 * n)], ms[int(.975 * n) - 1]


def zdarzenia(px):
    rets = {}
    for s, p in px.items():
        ds = sorted(p)
        rets[s] = {b: p[b] / p[a] - 1 for a, b in zip(ds, ds[1:]) if p[a] > 0}
    days = sorted({d for r in rets.values() for d in r})
    srednia = {}
    for d in days:
        xs = [r[d] for r in rets.values() if d in r and abs(r[d]) < 0.6]   # skip broken prints
        if len(xs) >= 5:
            srednia[d] = st.fmean(xs)
    ev = []
    for s, p in px.items():
        ds = [d for d in sorted(p) if d in srednia and d in rets[s]]
        last = -10 ** 9
        for i, d in enumerate(ds):
            ex = rets[s][d] - srednia[d]
            if abs(ex) < PROG or abs(rets[s][d]) >= 0.6 or i - last < ODSTEP or i + OKNO + 1 >= len(ds):
                continue
            last = i
            wej, wyj = ds[i + 1], ds[i + 1 + OKNO]
            rynek = 1.0
            for d2 in ds[i + 2:i + 2 + OKNO]:
                rynek *= 1 + srednia[d2]
            ev.append({"s": s, "d": d, "kier": "w górę" if ex > 0 else "w dół", "skok": ex,
                       "wynik": p[wyj] / p[wej] - 1 - (rynek - 1)})
    return ev


def pct(x, d=2):
    return "—" if x is None else ("%+.*f%%" % (d, 100 * x)).replace(".", ",").replace("-", "−")


def main():
    px = {s: dzienne(s) for s in SPOLKI}
    brak = [s for s, p in px.items() if len(p) < 500]
    px = {s: p for s, p in px.items() if len(p) >= 500}
    ev = zdarzenia(px)
    L = ["# Niespodzianki w spółkach z GPW: wyniki (%s)" % dt.date.today().strftime("%d.%m.%Y"), "",
         "Reguły: [REGULA.md](REGULA.md). Spółek: %d (%s)%s. Zdarzeń: %d." % (
             len(px), ", ".join(sorted(px)), ("; pominięte, za mało danych: " + ", ".join(brak)) if brak else "", len(ev)),
         "Wynik = 20 sesji od zamknięcia dnia po zdarzeniu, ponad średnią listy, przed kosztami; koszt 0,4% liczony "
         "zawsze przeciw sygnałowi.", "",
         "| kierunek | okres | zdarzeń | średni wynik | trafność kierunku | 95% przedział (po kosztach) | ocena |",
         "|---|---|---|---|---|---|---|"]
    wnioski = {}
    for kier in ("w górę", "w dół"):
        for okres, f in (("do 2015", lambda d: d < "2016"), ("od 2016", lambda d: d >= "2016")):
            e = [x for x in ev if x["kier"] == kier and f(x["d"])]
            if not e:
                continue
            znak = 1 if kier == "w górę" else -1
            po = [(x["d"][:7], znak * x["wynik"] - KOSZT) for x in e]   # as a trade in the signal's direction
            lo, hi = boot(po)
            m = st.fmean(x["wynik"] for x in e)
            traf = sum(znak * x["wynik"] > 0 for x in e) / len(e)
            ok = okres == "od 2016" and lo is not None and lo > 0
            if okres == "od 2016":
                wnioski[kier] = ok
            L.append("| %s | %s | %d | %s | %d%% | [%s; %s] | %s |" % (
                kier, okres, len(e), pct(m), round(100 * traf), pct(lo), pct(hi),
                ("ZALICZONE" if ok else "NIEZALICZONE") if okres == "od 2016" else "tylko porównanie"))
    L += ["", "Przedział dotyczy transakcji w kierunku sygnału (kupno po skoku w górę, sprzedaż po skoku w dół) po "
          "kosztach: musi być cały powyżej zera.", ""]
    # per company, from 2016, both directions
    L += ["## Spółki od 2016 (średni wynik 20 sesji po skoku)", "", "| spółka | skoki w górę | wynik | skoki w dół | wynik |",
          "|---|---|---|---|---|"]
    for s in sorted(px):
        u = [x["wynik"] for x in ev if x["s"] == s and x["kier"] == "w górę" and x["d"] >= "2016"]
        d = [x["wynik"] for x in ev if x["s"] == s and x["kier"] == "w dół" and x["d"] >= "2016"]
        L.append("| %s | %d | %s | %d | %s |" % (s, len(u), pct(st.fmean(u)) if u else "—", len(d), pct(st.fmean(d)) if d else "—"))
    L += ["", "<i>Pojedyncze spółki mają po kilkanaście zdarzeń: ich wyniki to w dużej części przypadek.</i>".replace("<i>", "*").replace("</i>", "*")]
    open(os.path.join(HERE, "WYNIKI.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L[:16]))
    return wnioski


if __name__ == "__main__":
    main()
