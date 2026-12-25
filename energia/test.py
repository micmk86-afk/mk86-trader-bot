"""Energy seasonality: buy July, sell December (rule: energia/REGULA.md). python3 energia/test.py"""
import json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import test as T  # noqa: E402  (yahoo download + window helper)
INSTR = {"UNG": "gaz ziemny (ETF)", "NG=F": "gaz ziemny (kontrakt, odniesienie)", "USO": "ropa WTI (ETF)", "BNO": "ropa Brent (ETF)",
         "XLE": "spółki energetyczne USA", "XOP": "wydobycie ropy i gazu", "VDE": "energia (Vanguard)", "XLU": "prąd i media USA",
         "VPU": "media (Vanguard)", "KOL": "węgiel (2008–2020)", "ICLN": "czysta energia", "EXH1.DE": "ropa i gaz Europa",
         "EXH9.DE": "media Europa"}
KOSZT_ETF, KOSZT_CFD = 0.01, 0.001 + 0.088 * 5 / 12
LATA = range(2000, 2026)
MIES = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]



def _okno(c, y):
    k = sorted(c)
    a = [d for d in k if d >= "%d-07-01" % y][:1]; b = [d for d in k if d >= "%d-12-01" % y][:1]
    if not a or not b or b[0][:4] != str(y) or a[0][:7] != "%d-07" % y:
        return None
    return c[b[0]] / c[a[0]] - 1


def miesiace(c):
    k = sorted(c); last = {}
    for d in k:
        last[d[:7]] = c[d]
    ms = sorted(last); out = {m: [] for m in range(1, 13)}
    for a, b in zip(ms, ms[1:]):
        out[int(b[5:7])].append(last[b] / last[a] - 1)
    return {m: (round(100 * st.fmean(v), 1), round(100 * sum(x > 0 for x in v) / len(v))) for m, v in out.items() if v}


def main():
    ceny = {s: T.yahoo(s) for s in list(INSTR) + ["SPY"]}
    spy = {y: _okno(ceny["SPY"], y) for y in LATA}
    n = sum(1 for s in INSTR if ceny[s]); z = 1 - 0.05 / n
    wynik = {"instrumenty": {}}; L = ["Kup 1 lipca, sprzedaj 1 grudnia (po kosztach prawdziwego ETF 1%; CFD ok. 3,8%):"]
    for s, nm in INSTR.items():
        c = ceny[s]
        if not c:
            L.append("  %-8s brak danych" % s); continue
        r = {y: _okno(c, y) for y in LATA}; r = {y: v for y, v in r.items() if v is not None}
        if len(r) < 6:
            L.append("  %-8s za mało lat" % s); continue
        net = [v - KOSZT_ETF for v in r.values()]
        nad = [r[y] - spy[y] for y in r if spy.get(y) is not None]
        rnd = random.Random(4); bs = sorted(st.fmean(rnd.choice(net) for _ in net) for _ in range(5000))
        lo = bs[int((1 - z) * len(bs))]
        pol = len(net) // 2; h1, h2 = st.fmean(net[:pol]), st.fmean(net[pol:])
        tr = sum(x > 0 for x in net) / len(net)
        ok = st.fmean(net) > 0 and st.fmean(nad) > 0 and lo > 0 and tr >= 0.6 and h1 > 0 and h2 > 0
        mies = miesiace(c)
        wynik["instrumenty"][s] = {"nazwa": nm, "lat": len(net), "od": min(r), "sr_po_kosztach": round(100 * st.fmean(net), 1),
                                    "sr_cfd": round(100 * (st.fmean(r.values()) - KOSZT_CFD), 1), "wobec_sp500": round(100 * st.fmean(nad), 1),
                                    "plus_proc": round(100 * tr), "polowy": [round(100 * h1, 1), round(100 * h2, 1)], "dolna": round(100 * lo, 1),
                                    "najgorszy": round(100 * min(net), 1), "najlepszy": round(100 * max(net), 1), "zaliczona": ok,
                                    "miesiace": mies, "lata": {str(y): round(100 * v, 1) for y, v in r.items()}}
        L.append("  %-8s %-34s %2d lat: %+6.1f%% (CFD %+6.1f%%), wobec S&P %+6.1f, na plusie %3d%%, połowy %+.1f/%+.1f, najgorzej %+.0f%% → %s"
                 % (s, nm, len(net), 100 * st.fmean(net), 100 * (st.fmean(r.values()) - KOSZT_CFD), 100 * st.fmean(nad), 100 * tr,
                    100 * h1, 100 * h2, 100 * min(net), "ZALICZONA" if ok else "nie"))
    L.append("Średni zwrot w miesiącu (lata na plusie):")
    for s in ("UNG", "NG=F", "XLE", "XLU", "USO"):
        m = wynik["instrumenty"].get(s, {}).get("miesiace")
        if m:
            L.append("  %-5s " % s + "  ".join("%s %+.1f(%d%%)" % (MIES[k - 1], v[0], v[1]) for k, v in sorted(m.items())))
    json.dump(wynik, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
