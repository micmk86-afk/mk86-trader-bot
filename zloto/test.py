"""Gold and silver seasonality (rule: zloto/REGULA.md). python3 zloto/test.py"""
import json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import test as T  # noqa: E402
MIES = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]
K_ETF, K_CFD = 0.01, 0.001 + 0.088 * 7 / 12


def pierwsza(k, data):
    i = next((d for d in k if d >= data), None)
    return i if i and i[:7] == data[:7] else None


def okna(c, fx=None):
    k = sorted(c); w, poza = {}, {}
    v = (lambda d: c[d] * (fx_at(fx, d) if fx else 1))
    for y in range(2000, 2026):
        a, b, a0 = pierwsza(k, "%d-07-01" % y), pierwsza(k, "%d-02-01" % (y + 1)), pierwsza(k, "%d-02-01" % y)
        if a and b:
            w[y] = v(b) / v(a) - 1
        if a0 and a:
            poza[y] = v(a) / v(a0) - 1
    return w, poza


_FXK = {}


def fx_at(fx, d):
    k = _FXK.setdefault(id(fx), sorted(fx))
    import bisect
    i = bisect.bisect_right(k, d) - 1
    return fx[k[max(i, 0)]]


def miesiace(c):
    k = sorted(c); last = {}
    for d in k:
        last[d[:7]] = c[d]
    ms = sorted(last); out = {m: [] for m in range(1, 13)}
    for a, b in zip(ms, ms[1:]):
        out[int(b[5:7])].append(last[b] / last[a] - 1)
    return {m: (round(100 * st.fmean(v), 1), round(100 * sum(x > 0 for x in v) / len(v))) for m, v in out.items() if v}


def main():
    usd = T.yahoo("PLN=X"); wynik = {}; L = ["Kup 1 lipca, sprzedaj 1 lutego (w złotych, ETF po kosztach 1%; CFD ok. 5,2%):"]
    for s, nm, glowny in (("GLD", "złoto ETF", True), ("SLV", "srebro ETF", True), ("GC=F", "złoto kontrakt", False), ("SI=F", "srebro kontrakt", False)):
        c = T.yahoo(s)
        w, poza = okna(c, usd)
        net = [x - K_ETF for x in w.values()]; pz = list(poza.values())
        rnd = random.Random(6); bs = sorted(st.fmean(rnd.choice(net) for _ in net) for _ in range(5000))
        lo = bs[int(0.0125 * len(bs))]; tr = sum(x > 0 for x in net) / len(net); h = len(net) // 2
        h1, h2 = st.fmean(net[:h]), st.fmean(net[h:])
        ok = glowny and st.fmean(net) > 0 and st.fmean(w.values()) > st.fmean(pz) and lo > 0 and tr >= 0.6 and h1 > 0 and h2 > 0
        wynik[s] = {"nazwa": nm, "lat": len(net), "okno_po_kosztach": round(100 * st.fmean(net), 1), "cfd": round(100 * (st.fmean(w.values()) - K_CFD), 1),
                    "luty_lipiec": round(100 * st.fmean(pz), 1), "plus": round(100 * tr), "polowy": [round(100 * h1, 1), round(100 * h2, 1)],
                    "dolna": round(100 * lo, 1), "najgorszy": round(100 * min(net), 1), "zaliczona": ok, "miesiace_usd": miesiace(c),
                    "lata": {str(y): round(100 * v, 1) for y, v in w.items()}}
        L.append("  %-5s %-16s %2d lat: lipiec→luty %+5.1f%% (CFD %+5.1f%%), luty→lipiec %+5.1f%%, na plusie %d%%, połowy %+.1f/%+.1f, dolna %+.1f, najgorzej %+.0f%% → %s"
                 % (s, nm, len(net), 100 * st.fmean(net), 100 * (st.fmean(w.values()) - K_CFD), 100 * st.fmean(pz), 100 * tr, 100 * h1, 100 * h2, 100 * lo,
                    100 * min(net), ("ZALICZONA" if ok else "nie") if glowny else "opis"))
    L.append("Średnio w miesiącu, w dolarach (lata na plusie):")
    for s in ("GC=F", "SI=F"):
        L.append("  %-5s " % s + "  ".join("%s %+.1f(%d%%)" % (MIES[k - 1], v[0], v[1]) for k, v in sorted(wynik[s]["miesiace_usd"].items())))
    json.dump(wynik, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
