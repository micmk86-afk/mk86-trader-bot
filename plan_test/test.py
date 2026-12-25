"""The whole IKE plan in real-life form, on history 2008-2026 (python3 plan_test/test.py).

500 zl on the deposit day every month, split by ike.plan_zakupu (buy what is missing, never sell),
XTB costs: 0.5% FX on the EUR funds (VWCE, XEON), 0 commission. Fund fees are already in the proxy prices.
Compared with: all stocks, all euro-cash, the plan with yearly selling rebalance, and the plan run by a
"panicking" investor who sells everything after -10% and buys back only after the market recovers.
"""
import datetime as dt, importlib.util, json, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import ike  # noqa: E402
spec = importlib.util.spec_from_file_location("zm", os.path.join(ROOT, "zmiennosc", "test.py"))
zm = importlib.util.module_from_spec(spec); spec.loader.exec_module(zm)
WPLATA, FX = 500.0, 0.005
CEL = {"e": .25, "b": .35, "c": .40}
FXK = {"e": FX, "b": 0.0, "c": FX}


def dni_wplat(days):
    out, seen = [], set()
    for d in days:
        if d.day >= 11 and (d.year, d.month) not in seen:
            seen.add((d.year, d.month)); out.append(d)
    return set(out)


def symuluj(days, p, wariant, od=None, do=None):
    """p: {'e','b','c'} price dicts. Returns [(date, value, deposited)]."""
    dd = [d for d in days if (od is None or d >= od) and (do is None or d <= do)]
    wp = dni_wplat(dd)
    j = {k: 0.0 for k in CEL}; wplacone = 0.0; hist = []
    panika = False; szczyt_rynku = 0.0
    for d in dd:
        px = {k: p[k][d] for k in CEL}
        wart = sum(j[k] * px[k] for k in CEL)
        if wariant == "panika":   # sells when world stocks are 20% below their top (a bear market in the news)
            szczyt_rynku = max(szczyt_rynku, px["e"])
            if not panika and wart > 0 and px["e"] < 0.8 * szczyt_rynku:
                gotowka = sum(j[k] * px[k] * (1 - FXK[k]) for k in CEL)   # sell everything
                j = {k: 0.0 for k in CEL}; j["c"] = gotowka * (1 - FX) / px["c"]; panika = True
            elif panika and px["e"] >= szczyt_rynku * 0.999:
                wart = j["c"] * px["c"] * (1 - FX); j["c"] = 0.0     # back to the plan
                for k in CEL:
                    j[k] += wart * CEL[k] * (1 - FXK[k]) / px[k]
                panika = False
        if d in wp:
            wplacone += WPLATA
            if wariant == "akcje":
                kw = {"e": WPLATA, "b": 0, "c": 0}
            elif wariant == "gotowka" or (wariant == "panika" and panika):
                kw = {"e": 0, "b": 0, "c": WPLATA}
            else:
                c = {"kwota_zl": WPLATA, "podzial": CEL, "stan": {"jednostki": j}}
                kw = ike.plan_zakupu(c, px)
            for k, z in kw.items():
                j[k] += z * (1 - FXK[k]) / px[k]
            if wariant == "rok" and d.month == 1:   # yearly sell-and-rebalance
                wart = sum(j[k] * px[k] for k in CEL)
                koszt = sum(abs(wart * CEL[k] - j[k] * px[k]) * FXK[k] for k in CEL)
                j = {k: (wart - koszt) * CEL[k] / px[k] for k in CEL}
        hist.append((d, sum(j[k] * px[k] for k in CEL), wplacone))
    return hist


def spadek(h):
    """Worst fall of the account as a % of money in it, deposits removed (time-weighted)."""
    idx, szczyt, mdd = 1.0, 1.0, 0.0
    for (d0, v0, w0), (d1, v1, w1) in zip(h, h[1:]):
        if v0 > 0:
            idx *= (v1 - (w1 - w0)) / v0
        szczyt = max(szczyt, idx); mdd = min(mdd, idx / szczyt - 1)
    return mdd


def inflacja():
    rr = json.load(open(os.path.join(ROOT, "ike_historia", "inflacja_pl.json")))["rr"]
    return {k: (1 + v / 100) ** (1 / 12) - 1 for k, v in rr.items()}


def realnie(h):
    """Final value and deposits, both in today's zloty."""
    inf = inflacja(); f = 1.0; mies = None; fw = []
    for d, v, w in h:
        if mies != d.strftime("%Y-%m"):
            mies = d.strftime("%Y-%m"); f *= 1 + inf.get(mies, 0.0)
        fw.append((w, f))
    wpl, prev = 0.0, 0.0
    for w, ff in fw:
        if w > prev:
            wpl += (w - prev) * f / ff; prev = w
    return h[-1][1], wpl


WAR = [("plan", "Twój plan IKE (wpłaty dokupują brakujące)"), ("rok", "Plan + sprzedaż i wyrównanie raz w roku"),
       ("panika", "Plan, ale panika: sprzedaj przy −20% na giełdzie"),
       ("akcje", "Same akcje świata"), ("gotowka", "Sama euro-gotówka (XEON)")]


def main():
    days, eq, b, cash = zm.nogi()
    p = {"e": eq, "b": b, "c": cash}
    wynik = {"okres": [str(days[0]), str(days[-1])], "warianty": {}, "lata": {}, "okna5": {}}
    L = ["Okres %s – %s, wpłata %d zł co miesiąc" % (days[0], days[-1], WPLATA)]
    for k, nm in WAR:
        h = symuluj(days, p, k)
        v, w = h[-1][1], h[-1][2]
        wynik["warianty"][k] = {"nazwa": nm, "wplacone": round(w), "wartosc": round(v), "zysk": round(v - w),
                                "spadek": round(100 * spadek(h), 1)}
        L.append("%-48s wpłacone %6.0f  wartość %7.0f  zysk %+7.0f  największy spadek %5.1f%%" % (nm, w, v, v - w, 100 * spadek(h)))
        lata = {}
        for r in range(days[0].year + 1, days[-1].year + 1):   # each calendar year: return on money held
            hr = [x for x in h if x[0].year == r]
            pocz = [x for x in h if x[0].year == r - 1][-1]
            dop = hr[-1][2] - pocz[2]; zysk = hr[-1][1] - pocz[1] - dop
            baza = pocz[1] + dop / 2
            lata[r] = round(100 * zysk / baza, 1) if baza > 0 else None
        wynik["lata"][k] = lata
    # 5-year windows (the real plan length): start every month 2008-2021
    for k, _ in WAR:
        res = []
        starty = sorted({dt.date(d.year, d.month, 1) for d in days if d <= days[-1] - dt.timedelta(days=5 * 365)})
        for s in starty:
            h = symuluj(days, p, k, s, dt.date(s.year + 5, s.month, 1))
            if len(h) > 200:
                res.append((s, h[-1][1] - h[-1][2], h[-1][2], spadek(h)))
        zyski = [r[1] / r[2] for r in res]
        wynik["okna5"][k] = {"okien": len(res), "sredni_zysk_proc": round(100 * st.fmean(zyski), 1),
                             "najgorszy_proc": round(100 * min(zyski), 1), "najlepszy_proc": round(100 * max(zyski), 1),
                             "na_minusie_proc": round(100 * sum(z < 0 for z in zyski) / len(zyski)),
                             "spadek_ponad_10_proc": round(100 * sum(r[3] < -0.10 for r in res) / len(res)),
                             "najgorszy_start": str(min(res, key=lambda r: r[1] / r[2])[0])}
    for k, nm in WAR:
        o = wynik["okna5"][k]
        L.append("5 lat, %-40s śr. %+5.1f%%  najgorzej %+5.1f%% (start %s)  strata w %d%% okien  spadek >10%% w %d%%" % (
            nm[:40], o["sredni_zysk_proc"], o["najgorszy_proc"], o["najgorszy_start"], o["na_minusie_proc"], o["spadek_ponad_10_proc"]))
    hp = symuluj(days, p, "plan")
    v, wr = realnie(hp)
    wynik["realnie_plan"] = {"wartosc": round(v), "wplaty_w_dzisiejszych_zl": round(wr)}
    L.append("Plan wobec inflacji: wartość %d zł, wpłaty w dzisiejszych złotych %d zł → realnie %+d zł" % (v, wr, v - wr))
    json.dump(wynik, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
