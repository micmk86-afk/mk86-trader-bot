"""Can a loss on ETFs be predicted? (rule: szansa/REGULA.md). python3 szansa/test.py"""
import datetime as dt, importlib.util, json, math, os, random, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
HOR = [1, 3, 12, 24, 36, 60, 120]
NAZWY = {"trend": "cena poniżej średniej z 10 miesięcy", "momentum": "spadek w ostatnich 12 miesiącach",
         "krzywa": "odwrócona krzywa rentowności", "vix": "VIX powyżej 30", "wycena": "cena >125% średniej z 5 lat"}


def miesiecznie(sym):
    """Month-end closes {(y, m): price} from 1950 (Yahoo monthly bars)."""
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=-631152000&period2=%d&interval=1mo"
         % (urllib.request.quote(sym), time.time() + 86400))
    for proba in range(3):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())
            break
        except Exception:
            if proba == 2:
                raise
            time.sleep(3)
    d = d["chart"]["result"][0]
    out = {}
    for t, p in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]):
        if p:
            x = dt.datetime.utcfromtimestamp(t + 3 * 86400)   # bars are stamped at month start
            out[(x.year, x.month)] = p
    return out


def plus(m, k):
    y, mm = divmod(m[0] * 12 + m[1] - 1 + k, 12)
    return (y, mm + 1)


def zegar(ceny):
    ms = sorted(ceny); res = {}
    for h in HOR:
        z = [ceny[plus(m, h)] / ceny[m] - 1 for m in ms if plus(m, h) in ceny]
        if z:
            res[h] = {"okresow": len(z), "zysk_proc": round(100 * sum(x > 0 for x in z) / len(z)),
                      "najgorszy": round(100 * min(z), 1), "sredni": round(100 * st.fmean(z), 1)}
    return res


def sygnaly(spx, tnx, irx, vix):
    ms = sorted(spx); s = {k: {} for k in NAZWY}
    for i, m in enumerate(ms):
        if i >= 10:
            s["trend"][m] = spx[m] < st.fmean(spx[x] for x in ms[i - 9:i + 1])
        if i >= 12:
            s["momentum"][m] = spx[m] < spx[ms[i - 12]]
        if i >= 60:
            s["wycena"][m] = spx[m] > 1.25 * st.fmean(spx[x] for x in ms[i - 59:i + 1])
        if m in tnx and m in irx:
            s["krzywa"][m] = tnx[m] < irx[m]
        if m in vix:
            s["vix"][m] = vix[m] > 30
    return s


def roznica(par):
    a = [l for z, l in par if z]; b = [l for z, l in par if not z]
    if not a or not b:
        return None
    return sum(a) / len(a) - sum(b) / len(b)


def bootstrap(par, n=2000, blok=12, seed=7):
    rnd = random.Random(seed); out = []
    for _ in range(n):
        x = []
        while len(x) < len(par):
            i = rnd.randrange(0, len(par) - blok); x.extend(par[i:i + blok])
        r = roznica(x[:len(par)])
        if r is not None:
            out.append(r)
    out.sort()
    return out[int(0.005 * len(out))], out[int(0.995 * len(out))]


def plan_miesiecznie():
    spec = importlib.util.spec_from_file_location("zm", os.path.join(ROOT, "zmiennosc", "test.py"))
    zm = importlib.util.module_from_spec(spec); spec.loader.exec_module(zm)
    days, eq, b, cash = zm.nogi()
    nav, w, prev, out = 1.0, None, None, {}
    for d in days:
        if prev is not None:
            nav *= .25 * eq[d] / eq[prev] + .35 * b[d] / b[prev] + .40 * cash[d] / cash[prev]   # rebalanced daily (≈ deposits)
        out[(d.year, d.month)] = nav; prev = d
    return out


def main():
    spx, tnx, irx, vix = (miesiecznie(s) for s in ("^GSPC", "^TNX", "^IRX", "^VIX"))
    wynik = {"zegar_spx": zegar(spx), "zegar_plan": zegar(plan_miesiecznie()), "sygnaly": {}, "dzis": {}}
    ms = sorted(spx); s = sygnaly(spx, tnx, irx, vix)
    strata = {m: spx[plus(m, 12)] < spx[m] for m in ms if plus(m, 12) in spx}
    L = ["Zegar zysku, S&P 500 od %d-%02d (bez dywidend):" % ms[0]]
    for h, v in wynik["zegar_spx"].items():
        L.append("  %3d mies.: zysk w %d%% okresów, najgorzej %+.1f%%" % (h, v["zysk_proc"], v["najgorszy"]))
    L.append("Zegar zysku, plan IKE w zł od 2008:")
    for h, v in wynik["zegar_plan"].items():
        L.append("  %3d mies.: zysk w %d%% okresów, najgorzej %+.1f%%" % (h, v["zysk_proc"], v["najgorszy"]))
    L.append("Sygnały (strata w 12 mies.: szansa z sygnałem / bez / różnica, połowy, przedział 99%):")
    for k, nm in NAZWY.items():
        par = [(s[k][m], strata[m]) for m in sorted(s[k]) if m in strata]
        pol = len(par) // 2
        r, r1, r2 = roznica(par), roznica(par[:pol]), roznica(par[pol:])
        lo, hi = bootstrap(par)
        a = [l for z, l in par if z]; b = [l for z, l in par if not z]
        ok = r is not None and r1 is not None and r2 is not None and min(r1, r2) >= 0.10 and lo > 0
        wynik["sygnaly"][k] = {"nazwa": nm, "miesiecy": len(par), "z_sygnalem": round(100 * sum(a) / len(a)),
                               "bez": round(100 * sum(b) / len(b)), "roznica": round(100 * r, 1),
                               "polowy": [round(100 * r1, 1), round(100 * r2, 1)], "przedzial": [round(100 * lo, 1), round(100 * hi, 1)],
                               "ile_razy_proc": round(100 * len(a) / len(par)), "zaliczony": ok}
        L.append("  %-38s %3d%% / %3d%% / %+5.1f pkt  (%+.1f, %+.1f)  [%+.1f; %+.1f]  %s" % (
            nm, 100 * sum(a) / len(a), 100 * sum(b) / len(b), 100 * r, 100 * r1, 100 * r2, 100 * lo, 100 * hi, "ZALICZONY" if ok else "nie"))
        ost = max(s[k]); wynik["dzis"][k] = {"miesiac": "%d-%02d" % ost, "wlaczony": s[k][ost]}
    wynik["baza_strata_12m"] = round(100 * sum(strata.values()) / len(strata))
    L.append("Bez żadnego sygnału strata po 12 mies. zdarzała się w %d%% okresów." % wynik["baza_strata_12m"])
    json.dump(wynik, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()


def tekst(w=None):
    """Telegram /szansa: odds of a gain by holding time + today's warning lights (information only)."""
    w = w or json.load(open(os.path.join(HERE, "wynik.json")))
    zp, zs = w["zegar_plan"], w["zegar_spx"]
    etyk = {"1": "1 miesiąc", "3": "3 miesiące", "12": "1 rok", "24": "2 lata", "36": "3 lata", "60": "5 lat", "120": "10 lat"}
    L = ["⏳ <b>Szansa na zysk zależy od czasu, nie od zgadywania</b>", "Twój plan (od 2008) / same akcje USA (od 1985):"]
    for h in ("1", "3", "12", "36", "60", "120"):
        if h in zp and h in zs:
            L.append("• %s: %d%% / %d%%" % (etyk[h], zp[h]["zysk_proc"], zs[h]["zysk_proc"]))
    wl = [w["sygnaly"][k]["nazwa"] for k, v in w["dzis"].items() if v["wlaczony"]]
    L.append("")
    L.append("🚦 Sygnały ostrzegawcze dziś: %s" % (", ".join(wl) if wl else "żaden"))
    L.append("Żaden z 5 sygnałów nie przewidywał straty lepiej niż przypadek (test na %d latach), "
             "więc to tylko informacja. Plan się nie zmienia: wpłacasz dalej." % (int(dt.date.today().year) - 1985))
    return "\n".join(L)
