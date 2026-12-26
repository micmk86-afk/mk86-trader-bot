"""Crash tests (rule: krach/REGULA.md): waiting times, buying the dip, shorting with a trend filter, time to profit."""
import datetime as dt, json, os, statistics as st, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def yahoo(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=631152000&period2=1798000000&interval=1d" % sym
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
    return {dt.datetime.utcfromtimestamp(t).date(): x for t, x in zip(r["timestamp"], c) if x}


def seria():
    spy = yahoo("SPY"); acwi = yahoo("ACWI"); usd = yahoo("PLN=X")
    d = sorted(set(acwi) & set(usd))
    wig = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
    return {"SPY": [spy[k] for k in sorted(spy)], "ACWI_zl": [acwi[k] * usd[k] for k in d], "WIG_mies": [wig[k] for k in sorted(wig)]}


def epizody(c, prog):
    """First day of each bear market crossing `prog` below the running peak: (i, peak, trough index, recovery index or None)."""
    out, szczyt, aktywny = [], c[0], False
    for i, x in enumerate(c):
        if x >= szczyt:
            szczyt, aktywny = x, False
        elif not aktywny and x <= szczyt * (1 - prog):
            aktywny = True
            j = next((k for k in range(i, len(c)) if c[k] >= szczyt), None)
            dno = min(range(i, j if j else len(c)), key=lambda k: c[k])
            pol = next((k for k in range(dno, len(c)) if c[k] >= c[dno] + (szczyt - c[dno]) / 2), None)
            out.append({"i": i, "szczyt": szczyt, "dno_spadek_proc": round(100 * (c[dno] / szczyt - 1), 1), "do_dna": dno - i,
                        "do_polowy": (pol - i) if pol is not None else None, "do_szczytu": (j - i) if j is not None else None})
    return out


def k1(S):
    out = {}
    for nazwa, c in S.items():
        out[nazwa] = {}
        for prog in (0.10, 0.20, 0.30, 0.40):
            e = epizody(c, prog)
            pol = [x["do_polowy"] for x in e if x["do_polowy"] is not None]; sz = [x["do_szczytu"] for x in e if x["do_szczytu"] is not None]
            out[nazwa]["%d" % (100 * prog)] = {"bess": len(e), "mediana_do_polowy": st.median(pol) if pol else None, "najdluzej_do_polowy": max(pol) if pol else None,
                                                 "mediana_do_szczytu": st.median(sz) if sz else None, "najdluzej_do_szczytu": max(sz) if sz else None,
                                                 "jeszcze_nie_odrobione": sum(x["do_szczytu"] is None for x in e),
                                                 "sredni_dalszy_spadek_do_dna_proc": round(st.fmean(x["dno_spadek_proc"] for x in e), 1) if e else None}
    return out


def k2(S):
    out = {}
    for nazwa, c, rok in (("SPY", S["SPY"], 252), ("WIG_mies", S["WIG_mies"], 12)):
        out[nazwa] = {}
        for prog in (0.20, 0.30, 0.40):
            e = epizody(c, prog); wyn = {}
            for lat in (1, 2, 3):
                h = lat * rok
                po = [c[x["i"] + h] / c[x["i"]] - 1 for x in e if x["i"] + h < len(c)]
                los = [c[i + h] / c[i] - 1 for i in range(len(c) - h)]
                wyn["%d_lat" % lat] = {"kupien": len(po), "po_spadku_proc": round(100 * st.fmean(po), 1) if po else None,
                                       "losowo_proc": round(100 * st.fmean(los), 1), "przewaga_pkt": round(100 * (st.fmean(po) - st.fmean(los)), 1) if po else None}
            out[nazwa]["%d" % (100 * prog)] = wyn
    out["zaliczony_prog"] = [p for p in ("20", "30", "40") if all((out[n][p][k]["przewaga_pkt"] or -1) > 0 for n in ("SPY", "WIG_mies") for k in ("1_lat", "2_lat", "3_lat"))]
    return out


def k3(S):
    out = {}
    for nazwa, c, n_sma, rok in (("SPY", S["SPY"], 200, 252), ("WIG_mies", S["WIG_mies"], 10, 12)):
        poz, szczyt, tr = None, c[0], []
        for i in range(n_sma, len(c)):
            sma = sum(c[i - n_sma:i]) / n_sma
            szczyt = max(szczyt, c[i])
            if poz is None and c[i] < sma and c[i] <= szczyt * 0.9:
                poz = i
            elif poz is not None and c[i] > sma:
                okres = (i - poz) / rok
                tr.append(1 - c[i] / c[poz] - 0.05 * okres - 0.002)
                poz, szczyt = None, c[i]
        out[nazwa] = {"transakcji": len(tr), "na_plus": sum(x > 0 for x in tr), "suma_proc": round(100 * sum(tr), 1),
                      "srednio_proc": round(100 * st.fmean(tr), 2) if tr else None, "najgorsza_proc": round(100 * min(tr), 1) if tr else None,
                      "najlepsza_proc": round(100 * max(tr), 1) if tr else None}
    out["zaliczony"] = all(out[n]["suma_proc"] > 0 for n in ("SPY", "WIG_mies"))
    return out


def k4(S):
    out = {}
    for nazwa, c, jedn in (("SPY", S["SPY"], "dni sesyjnych"), ("ACWI_zl", S["ACWI_zl"], "dni sesyjnych"), ("WIG_mies", S["WIG_mies"], "miesięcy")):
        kroki = [1, 5, 21, 63, 126, 252, 504, 756, 1260] if jedn != "miesięcy" else [1, 3, 6, 12, 24, 36, 60]
        tab = {}
        for n in kroki:
            if n < len(c):
                xs = [c[i + n] / c[i] - 1 for i in range(len(c) - n)]
                tab[str(n)] = round(100 * sum(x > 0 for x in xs) / len(xs), 1)
        out[nazwa] = {"jednostka": jedn, "szansa_na_plus_proc_po_n": tab}
    return out


def main():
    S = seria()
    wyn = {"K1_ile_czekac": k1(S), "K2_kupno_po_spadku": k2(S), "K3_zarabianie_na_spadku": k3(S), "K4_czekanie_na_zysk": k4(S)}
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
