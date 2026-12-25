"""Addenda of swieta_skan/REGULA.md: 1- and 2-month windows, and stocks named in two press articles."""
import json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import test as T  # noqa: E402
OKNA = {"10 sesji": ((12, 10), 0.001), "1 miesiąc": ((11, 25), 0.008), "2 miesiące": ((10, 25), 0.016)}
ARTYKULY = {"IndependentTrader 2026": "AMB.WA LISP.SW WWL.WA BBY ALE.WA LPP.WA SIG FDX V MA CARD.L IGR.L".split(),
            "StockWatch 2012": "WWL.WA COL.WA GRL.WA SEK.WA LPP.WA CCC.WA".split(),
            "ETF-y świąteczne": "XRT RTH ONLN IBUY XLY".split()}
RYNEK = {".SW": "EWL", ".L": "EWU"}


def koszyk(nad, wyb, lata, koszt):
    k = {}
    for y in lata:
        v = [nad[s][y] - koszt for s in wyb if s in nad and y in nad[s]]
        if v:
            k[y] = st.fmean(v)
    if len(k) < 5:
        return None
    rnd = random.Random(3); bs = sorted(st.fmean(rnd.choice(list(k.values())) for _ in k) for _ in range(5000))
    lo = bs[int(0.0085 * len(bs))]; sr = st.fmean(k.values()); tr = sum(v > 0 for v in k.values()) / len(k)
    return {"sr": round(100 * sr, 2), "dolna": round(100 * lo, 2), "trafnosc": round(100 * tr), "lat": len(k),
            "zaliczony": sr > 0 and lo > 0 and tr >= 0.6, "lata": {str(y): round(100 * v, 2) for y, v in k.items()}}


def main():
    us, gpw = T.wczytaj()
    extra = [s for v in ARTYKULY.values() for s in v if not s.endswith(".WA") or s.split(".")[0] + ".WA" not in gpw]
    for s in extra + ["EWL", "EWU"]:
        if s not in us:
            us[s] = T.yahoo(s)
    out = {"okna": {}, "artykuly": {}}
    L = []
    for nm, (od, koszt) in OKNA.items():
        do = (12, 24)
        rok = list(T.L1) + list(T.L2)
        spy = {y: T.okno(us["SPY"], y, od, do) for y in rok}
        nad = T.nadwyzki({s: c for s, c in us.items() if s not in ("SPY",) and c and not s.endswith((".SW", ".L", ".WA"))}, spy, od, do)
        gsr = {}
        allg = dict(gpw); allg.update({s: c for s, c in us.items() if s.endswith(".WA") and c})
        for y in rok:
            v = [T.okno(c, y, od, do) for c in gpw.values()]; v = [x for x in v if x is not None]
            gsr[y] = st.fmean(v) if v else None
        nad.update(T.nadwyzki(allg, gsr, od, do))
        for suf, ind in RYNEK.items():
            r = {y: T.okno(us[ind], y, od, do) for y in rok}
            nad.update(T.nadwyzki({s: c for s, c in us.items() if s.endswith(suf) and c}, r, od, do))
        wyb, ile = T.wybierz(nad)
        sk = koszyk(nad, wyb, T.L2, koszt)
        out["okna"][nm] = {"pewniakow": ile, "wybrane": wyb, "sprawdzian_2013_2025": sk}
        L.append("%s: pewniaków 2000–2012 %d; 20 najlepszych w 2013–2025: %+.2f%% na okno po kosztach CFD, dolna granica %+.2f, bije rynek w %d%% lat → %s"
                 % (nm, ile, sk["sr"], sk["dolna"], sk["trafnosc"], "ZALICZONY" if sk["zaliczony"] else "nie"))
        for art, lista in ARTYKULY.items():
            lata = T.L2 if "2012" in art else rok
            k = koszyk(nad, lista, lata, koszt)
            pojedyncze = {}
            for s in lista:
                r = [nad.get(s, {}).get(y) for y in lata]; r = [x for x in r if x is not None]
                pojedyncze[s] = None if not r else {"sr": round(100 * (st.fmean(r) - koszt), 2), "plus": "%d/%d" % (sum(x - koszt > 0 for x in r), len(r))}
            out["artykuly"].setdefault(art, {})[nm] = {"koszyk": k, "spolki": pojedyncze}
            if k:
                L.append("   %s: %+.2f%%, dolna %+.2f, bije rynek w %d%% z %d lat → %s" % (art, k["sr"], k["dolna"], k["trafnosc"], k["lat"], "ZALICZONY" if k["zaliczony"] else "nie"))
            L.append("      " + ", ".join("%s %s" % (s.split(".")[0], ("%+.1f%% (%s)" % (v["sr"], v["plus"])) if v else "brak danych") for s, v in pojedyncze.items()))
    json.dump(out, open(os.path.join(HERE, "okna.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "okna.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
