"""Every ETF: when to buy, how long to hold, when to sell (rule: etf_wszystkie/REGULA.md). python3 etf_wszystkie/test.py"""
import concurrent.futures as cf, datetime as dt, json, os, random, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "swieta_skan"))
import test as T  # noqa: E402
WLASNE = {"VWCE.DE": "Vanguard FTSE All-World", "IUSQ.DE": "iShares MSCI ACWI", "IWDA.AS": "iShares Core MSCI World",
          "EIMI.L": "iShares Core MSCI EM IMI", "SXR8.DE": "iShares Core S&P 500", "VOO": "Vanguard S&P 500 (USA)",
          "EQQQ.DE": "Invesco Nasdaq-100", "EXSA.DE": "iShares STOXX Europe 600", "ETFBW20TR.WA": "Beta ETF WIG20TR",
          "SGLN.L": "iShares Physical Gold", "ETFBTBSP.WA": "Beta ETF obligacje (Twój)", "XEON.DE": "Xtrackers euro-gotówka (Twój)",
          "SPY": "S&P 500 (USA, od 1993)", "ACWI": "akcje świata (USA)"}
KRAJE = ("EWJ EWG EWQ EWI EWP EWU EWC EWA EWZ EWW EWY EWT EWH EWS INDA FXI MCHI EPOL TUR EZA ECH EWD EWN EWL EWK EWO EWM "
         "EIS ENZL EIDO EPHE THD VNM GREK EIRL ARGT EPU NORW EDEN EFNL KSA QAT UAE EWX EZU").split()
MIES = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]
CASH = 0.0015


def miesieczne(c):
    last = {}
    for d in sorted(c):
        last[d[:7]] = c[d]
    return last


def zwroty(last):
    ms = sorted(last)
    return {b: last[b] / last[a] - 1 for a, b in zip(ms, ms[1:])}


def szansa(last, h):
    ms = sorted(last); z = [last[ms[i + h]] / last[ms[i]] - 1 for i in range(len(ms) - h)]
    return (round(100 * sum(x > 0 for x in z) / len(z)), round(100 * min(z))) if len(z) >= 12 else None


def sym_sprzedaz(last, regula, od, do):
    ms = [m for m in sorted(last) if od <= m <= do]
    if len(ms) < 60:
        return None
    hold = last[ms[-1]] / last[ms[0]]
    w, w_in, wejscie, szczyt, czekaj = 1.0, True, last[ms[0]], last[ms[0]], 0
    for i in range(1, len(ms)):
        p0, p1 = last[ms[i - 1]], last[ms[i]]
        if w_in:
            w *= p1 / p0; szczyt = max(szczyt, p1)
            if (regula == "zysk20" and p1 >= wejscie * 1.2) or (regula == "spadek10" and p1 <= szczyt * 0.9):
                w_in = False; w *= 0.99; czekaj = 1
        else:
            w *= 1 + CASH
            sma = st.fmean(last[m] for m in ms[max(0, i - 9):i + 1])
            if (regula == "zysk20" and czekaj <= 0) or (regula == "spadek10" and p1 > sma):
                w_in = True; w *= 0.99; wejscie = szczyt = p1
            czekaj -= 1
    return w / hold - 1


def main():
    lista = dict(WLASNE)
    lista.update({s: "kraj" for s in KRAJE}); lista.update({s: "sektor/surowiec/obligacje" for s in T.ETF if s not in lista})
    with cf.ThreadPoolExecutor(8) as ex:
        dane = dict(zip(lista, ex.map(T.yahoo, lista)))
    wiersze, przewagi, spr = [], [], {"zysk20": {"2000–2012": [], "2013–2025": []}, "spadek10": {"2000–2012": [], "2013–2025": []}}
    for s, nm in lista.items():
        c = dane.get(s)
        if not c or len(c) < 250:
            wiersze.append({"symbol": s, "nazwa": nm, "brak": True}); continue
        last = miesieczne(c); r = zwroty(last); ms = sorted(last)
        lat = (dt.date.fromisoformat(ms[-1] + "-01") - dt.date.fromisoformat(ms[0] + "-01")).days / 365.25
        cagr = (last[ms[-1]] / last[ms[0]]) ** (1 / lat) - 1 if lat > 1 else None
        sz, dd = 0, 0
        for m in ms:
            sz = max(sz, last[m]); dd = min(dd, last[m] / sz - 1)
        sr_m = {mm: st.fmean([v for k, v in r.items() if int(k[5:7]) == mm]) for mm in range(1, 13) if any(int(k[5:7]) == mm for k in r)}
        best_all = max(sr_m, key=sr_m.get) if sr_m else None
        w = {"symbol": s, "nazwa": nm, "od": ms[0], "lat": round(lat, 1), "rocznie": round(100 * cagr, 1) if cagr is not None else None,
             "spadek": round(100 * dd), "szansa": {h: szansa(last, h) for h in (1, 12, 36, 60, 120)},
             "najlepszy_miesiac_hist": MIES[best_all - 1] if best_all else None}
        is_ = {mm: [v for k, v in r.items() if int(k[5:7]) == mm and k[:4] <= "2012"] for mm in range(1, 13)}
        oos = {k: v for k, v in r.items() if k[:4] >= "2013" and k[:4] <= "2025"}
        if all(len(v) >= 10 for v in is_.values()) and len(oos) >= 120:
            b = max(is_, key=lambda mm: st.fmean(is_[mm]))
            vb = [v for k, v in oos.items() if int(k[5:7]) == b]
            prz = st.fmean(vb) - st.fmean(oos.values()) - 0.01
            przewagi.append(prz); w["miesiac_2000_2012"] = MIES[b - 1]; w["przewaga_potem"] = round(100 * prz, 2)
        for reg in spr:
            for nmp, (od, do) in {"2000–2012": ("2000-01", "2012-12"), "2013–2025": ("2013-01", "2025-12")}.items():
                x = sym_sprzedaz(last, reg, od, do)
                if x is not None and lat >= 15:
                    spr[reg][nmp].append(x); w.setdefault("sprzedaz", {}).setdefault(reg, {})[nmp] = round(100 * x, 1)
        wiersze.append(w)
    rnd = random.Random(9); bs = sorted(st.fmean(rnd.choice(przewagi) for _ in przewagi) for _ in range(5000))
    lo = bs[int(0.0083 * len(bs))]
    ok1 = st.fmean(przewagi) > 0 and lo > 0
    L = ["ETF-ów z danymi: %d z %d" % (sum(1 for x in wiersze if not x.get("brak")), len(wiersze)),
         "1. Najlepszy miesiąc z 2000–2012 w latach 2013–2025 (po koszcie 1%%), %d ETF-ów: średnio %+.2f pkt wobec zwykłego miesiąca, dolna granica %+.2f, lepszy w %d%% ETF-ów → %s"
         % (len(przewagi), 100 * st.fmean(przewagi), 100 * lo, 100 * sum(p > 0 for p in przewagi) / len(przewagi), "ZALICZONY" if ok1 else "nie")]
    okn = {}
    for reg, d in spr.items():
        ok = all(v and sum(x > 0 for x in v) / len(v) >= 0.6 and st.median(v) > 0 for v in d.values())
        okn[reg] = ok
        L.append("3. Sprzedaż „%s”: " % ("po +20% zysku" if reg == "zysk20" else "po −10% od szczytu") + "; ".join(
            "%s: lepsza od trzymania w %d%% z %d ETF-ów, mediana %+.1f%%" % (k, 100 * sum(x > 0 for x in v) / len(v), len(v), 100 * st.median(v)) for k, v in d.items() if v)
            + " → %s" % ("ZALICZONA" if ok else "nie"))
    h = {hh: [x["szansa"][hh][0] for x in wiersze if not x.get("brak") and x["szansa"].get(hh)] for hh in (1, 12, 36, 60, 120)}
    L.append("2. Szansa zysku (mediana ETF-ów): " + ", ".join("%s: %d%%" % ({1: "1 mies.", 12: "1 rok", 36: "3 lata", 60: "5 lat", 120: "10 lat"}[k], st.median(v)) for k, v in h.items() if v))
    json.dump({"wiersze": wiersze, "test1": {"etf": len(przewagi), "sr": round(100 * st.fmean(przewagi), 2), "dolna": round(100 * lo, 2), "zaliczony": ok1},
               "test3": {k: {kk: (round(100 * st.median(v), 1), round(100 * sum(x > 0 for x in v) / len(v))) for kk, v in d.items() if v} for k, d in spr.items()},
               "test3_ok": okn, "szansa_mediana": {k: st.median(v) for k, v in h.items() if v}}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
