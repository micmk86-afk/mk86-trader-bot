"""Turn-of-month, buy-the-dip, threshold rebalancing (rule: trzy_testy/REGULA.md). python3 trzy_testy/test.py"""
import datetime as dt, importlib.util, json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import ike  # noqa: E402
import test as T  # noqa: E402


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


PT = _mod("pt", "plan_test/test.py")
CEL, FX, FXK, WPLATA = PT.CEL, PT.FX, PT.FXK, PT.WPLATA


# ---------- 1. turn of month ----------
def przelom(sym):
    c = T.yahoo(sym); ks = sorted(c)
    r = [(ks[i], c[ks[i]] / c[ks[i - 1]] - 1) for i in range(1, len(ks))]
    mies = {}
    for i, (d, _) in enumerate(r):
        mies.setdefault(d[:7], []).append(i)
    tom = set()
    for m, idx in mies.items():
        tom.update(idx[:3])          # first 3 sessions
        tom.add(idx[-1])             # last session
    def roznica(od, do):
        a = [x for i, (d, x) in enumerate(r) if od <= d[:4] <= do and i in tom]
        b = [x for i, (d, x) in enumerate(r) if od <= d[:4] <= do and i not in tom]
        return st.fmean(a) - st.fmean(b), a, b
    w = {}
    for od, do in (("2000", "2012"), ("2013", "2025")):
        diff, a, b = roznica(od, do)
        # block bootstrap by month
        ms = sorted({d[:7] for d, _ in r if od <= d[:4] <= do})
        byM = {m: ([r[i][1] for i in mies[m] if i in tom], [r[i][1] for i in mies[m] if i not in tom]) for m in ms}
        rnd = random.Random(3); bs = []
        for _ in range(2000):
            aa, bb = [], []
            for _ in ms:
                x, y = byM[rnd.choice(ms)]; aa += x; bb += y
            bs.append(st.fmean(aa) - st.fmean(bb))
        bs.sort()
        # strategy: CFD only on TOM days
        v, hold, dni = 1.0, 1.0, 0
        idx = [i for i, (d, _) in enumerate(r) if od <= d[:4] <= do]
        inn = False
        for i in idx:
            x = r[i][1]; hold *= 1 + x
            if i in tom:
                if not inn:
                    v *= 1 - 0.001; inn = True
                v *= 1 + x - 0.088 / 252; dni += 1
            else:
                inn = False; v *= 1 + 0.02 / 252
        lat = len(idx) / 252
        w[od + "–" + do] = {"roznica_pkt_dzien": round(100 * diff, 3), "dolna": round(100 * bs[int(0.0083 * len(bs))], 3),
                            "strategia_rocznie": round(100 * (v ** (1 / lat) - 1), 1), "trzymanie_rocznie": round(100 * (hold ** (1 / lat) - 1), 1),
                            "czas_w_rynku": round(100 * dni / len(idx)), "na_dzien_strat": round(100 * ((v ** (1 / max(dni, 1))) - 1), 3),
                            "na_dzien_trzym": round(100 * ((hold ** (1 / len(idx))) - 1), 3)}
    return w


# ---------- 2 & 3. IKE plan variants ----------
def symuluj(days, p, wariant, od=None, do=None):
    dd = [d for d in days if (od is None or d >= od) and (do is None or d <= do)]
    wp = PT.dni_wplat(dd)
    j = {k: 0.0 for k in CEL}; rez = 0.0; wpl = 0.0; hist = []; szczyt = 0.0
    for d in dd:
        px = {k: p[k][d] for k in CEL}
        szczyt = max(szczyt, px["e"])
        if d in wp:
            wpl += WPLATA
            c = {"kwota_zl": WPLATA, "podzial": CEL, "stan": {"jednostki": dict(j, c=j["c"])}}
            kw = ike.plan_zakupu(c, px)
            if wariant == "dolki":
                odl = kw.get("e", 0); kw["e"] = 0; rez += odl * (1 - FX) / px["c"]
            for k, z in kw.items():
                j[k] += z * (1 - FXK[k]) / px[k]
            if wariant == "prog":
                wart = sum(j[k] * px[k] for k in CEL)
                if wart > 0 and any(abs(j[k] * px[k] / wart - CEL[k]) >= 0.05 for k in CEL):
                    koszt = sum(abs(wart * CEL[k] - j[k] * px[k]) * FXK[k] for k in CEL)
                    j = {k: (wart - koszt) * CEL[k] / px[k] for k in CEL}
        if wariant == "dolki" and rez > 0 and px["e"] <= 0.85 * szczyt:
            kw_ = rez * px["c"] * (1 - FX); rez = 0.0; j["e"] += kw_ * (1 - FX) / px["e"]
        hist.append((d, sum(j[k] * px[k] for k in CEL) + rez * px["c"], wpl))
    return hist


def plan_testy():
    days, eq, b, cash = PT.zm.nogi()
    p = {"e": eq, "b": b, "c": cash}
    out = {}
    starty = sorted({dt.date(d.year, d.month, 1) for d in days if d <= days[-1] - dt.timedelta(days=5 * 365)})
    base = {s: symuluj(days, p, "plan", s, dt.date(s.year + 5, s.month, 1)) for s in starty}
    full_a = symuluj(days, p, "plan")
    for war in ("dolki", "prog", "rok"):
        lepsze, prz = 0, []
        for s in starty:
            if war == "rok":
                h = PT.symuluj(days, p, "rok", s, dt.date(s.year + 5, s.month, 1))
            else:
                h = symuluj(days, p, war, s, dt.date(s.year + 5, s.month, 1))
            a = base[s]
            prz.append(h[-1][1] - a[-1][1]); lepsze += h[-1][1] > a[-1][1]
        full = PT.symuluj(days, p, "rok") if war == "rok" else symuluj(days, p, war)
        out[war] = {"okien": len(starty), "lepsze_proc": round(100 * lepsze / len(starty)), "srednio_zl": round(st.fmean(prz)),
                    "calosc_zl": round(full[-1][1] - full_a[-1][1]), "spadek": round(100 * PT.spadek(full), 1),
                    "spadek_plan": round(100 * PT.spadek(full_a), 1), "wartosc_plan": round(full_a[-1][1]), "wplacone": round(full_a[-1][2])}
    return out, (str(days[0]), str(days[-1]))


def main():
    w1 = {s: przelom(s) for s in ("^GSPC", "ACWI")}
    g = w1["^GSPC"]; a, b = g["2000–2012"], g["2013–2025"]
    ok1 = (a["roznica_pkt_dzien"] > 0 and b["roznica_pkt_dzien"] > 0 and b["dolna"] > 0 and b["strategia_rocznie"] > 2.0
           and b["na_dzien_strat"] > b["na_dzien_trzym"])
    w23, okres = plan_testy()
    ok = {}
    for war in ("dolki", "prog"):
        x = w23[war]
        ok[war] = x["lepsze_proc"] >= 60 and x["calosc_zl"] > 0 and x["spadek"] >= x["spadek_plan"] - 1
    L = ["1. PRZEŁOM MIESIĄCA"]
    for s, w in w1.items():
        for o, v in w.items():
            L.append("   %-6s %s: dni przełomu lepsze o %+.3f pkt/dzień (dolna %+.3f); CFD tylko w te dni %.1f%%/rok (w rynku %d%% czasu), trzymanie %.1f%%/rok"
                     % (s, o, v["roznica_pkt_dzien"], v["dolna"], v["strategia_rocznie"], v["czas_w_rynku"], v["trzymanie_rocznie"]))
    L.append("   → %s" % ("ZALICZONY" if ok1 else "nie"))
    L.append("Plan IKE %s – %s, wpłacone %d zł, plan: %d zł, największy spadek %.1f%%" % (okres[0], okres[1], w23["prog"]["wplacone"], w23["prog"]["wartosc_plan"], w23["prog"]["spadek_plan"]))
    nm = {"dolki": "2. DOKUPOWANIE W SPADKACH", "prog": "3. REBALANS PROGOWY (5 pkt)", "rok": "   (opis) rebalans raz w roku"}
    for war in ("dolki", "prog", "rok"):
        x = w23[war]
        L.append("%s: lepszy od planu w %d%% z %d okien 5-letnich (średnio %+d zł), cały okres %+d zł, spadek %.1f%%%s"
                 % (nm[war], x["lepsze_proc"], x["okien"], x["srednio_zl"], x["calosc_zl"], x["spadek"],
                    (" → %s" % ("ZALICZONY" if ok[war] else "nie")) if war in ok else ""))
    json.dump({"przelom": w1, "przelom_ok": ok1, "plan": w23, "plan_ok": ok}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
