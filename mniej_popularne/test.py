"""Less popular crypto and niche ETFs: 3 daily rules, costs, history before 2024 and the vault from 2024.
Rule: mniej_popularne/REGULA.md (committed before computing). Information, not investment advice.
python3 mniej_popularne/test.py [--oficjalnie]   (--oficjalnie logs the one vault opening in lab/sejf.json)
"""
import datetime as dt, json, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import ochrona, moc, sejf

KRYPTO = [s + "-USD" for s in "LTC BCH XLM ALGO HBAR VET ATOM NEAR FIL XTZ EOS ZEC DASH ETC MANA SAND AAVE".split()]
ETF = "URA LIT REMX COPX SIL GDXJ KWEB ARKG TAN PBW XME EWZ EWW TUR EPOL VNM THD ECH PICK MOO".split()
KOSZT = {"krypto": 0.005, "etf": 0.007}
NA_TRANS = 1000.0
LIMIT = 1000


def seria(sym):
    r = ochrona.yahoo(sym, "20y", "1d")
    adj = r["indicators"]["adjclose"][0]["adjclose"]
    out = [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), c) for t, c in zip(r["timestamp"], adj) if c]
    return out


def sma(c, i, n):
    return sum(c[i - n + 1:i + 1]) / n if i >= n - 1 else None


def rsi2(c, i):
    if i < 2:
        return None
    zm = [c[k] - c[k - 1] for k in (i - 1, i)]
    up = sum(max(z, 0) for z in zm); dn = sum(max(-z, 0) for z in zm)
    return 100.0 if dn == 0 else 100 - 100 / (1 + up / dn)


def sygnaly(c, regula):
    """Yields (i_entry_signal, i_exit_signal) pairs; trades execute on the next close."""
    i, n = 0, len(c)
    while i < n - 2:
        wej = False
        if regula == "T" and i >= 100:
            a, b, a0, b0 = sma(c, i, 20), sma(c, i, 100), sma(c, i - 1, 20), sma(c, i - 1, 100)
            wej = a > b and a0 <= b0
        elif regula == "W" and i >= 20:
            wej = c[i] > max(c[i - 20:i])
        elif regula == "O" and i >= 200:
            r = rsi2(c, i)
            wej = r is not None and r < 10 and c[i] > sma(c, i, 200)
        if not wej:
            i += 1
            continue
        j = i + 1
        while j < n - 1:
            if regula == "T" and sma(c, j, 20) < sma(c, j, 100):
                break
            if regula == "W" and c[j] < min(c[j - 10:j]):
                break
            if regula == "O" and (c[j] > sma(c, j, 5) or j - (i + 1) >= 10):
                break
            j += 1
        if j >= n - 1:
            return          # still open at the end: not counted
        yield i, j
        i = j + 1


def transakcje(ser, regula, koszt):
    d = [x[0] for x in ser]; c = [x[1] for x in ser]
    dzienny = st.fmean(c[k] / c[k - 1] - 1 for k in range(1, len(c)))
    out = []
    for i, j in sygnaly(c, regula):
        we, wy = c[i + 1], c[j + 1]
        dni = j - i
        out.append({"od": d[i + 1], "do": d[j + 1], "netto": (1 - koszt) ** 2 * wy / we - 1, "dryf": dzienny * dni})
    return out


def staty(tr):
    if len(tr) < 3:
        return {"n": len(tr)}
    x = [t["netto"] for t in tr]
    m, s = st.fmean(x), st.stdev(x)
    t = m / (s / math.sqrt(len(x))) if s else 0.0
    return {"n": len(x), "od": str(min(t_["od"] for t_ in tr)), "do": str(max(t_["do"] for t_ in tr)),
            "srednio_proc": round(100 * m, 3), "dryf_proc": round(100 * st.fmean(t_["dryf"] for t_ in tr), 3),
            "na_plus_proc": round(100 * sum(v > 0 for v in x) / len(x)), "t": round(t, 2),
            "p": math.erfc(abs(t) / math.sqrt(2)) / 2 if t > 0 else 1.0,
            "zl": round(NA_TRANS * sum(x)), "werdykt": moc.werdykt(len(x), m, s)[1]}


def holm(ps, alfa=0.05):
    kolej = sorted(ps, key=ps.get); ok = {}; dalej = True
    for k, name in enumerate(kolej):
        dalej = dalej and ps[name] <= alfa / (len(ps) - k)
        ok[name] = dalej
    return ok


def main(oficjalnie=False):
    wyn, daty_sejfu = {}, []
    for grupa, syms in (("krypto", KRYPTO), ("etf", ETF)):
        dane = {}
        for s in syms:
            try:
                dane[s] = seria(s)
            except Exception as e:
                print("brak", s, type(e).__name__)
        for regula in "TWO":
            wszystkie = [t for s in dane for t in transakcje(dane[s], regula, KOSZT[grupa])]
            hist = sorted((t for t in wszystkie if t["do"] < sejf.SEJF_OD), key=lambda t: t["do"])[-LIMIT:]
            teraz = sorted((t for t in wszystkie if t["od"] >= sejf.SEJF_OD), key=lambda t: t["do"])[-LIMIT:]
            daty_sejfu += [t["od"] for t in teraz]
            wyn["%s %s" % (grupa, regula)] = {"historia": staty(hist), "teraz_sejf": staty(teraz)}
    ok = holm({k: v["historia"].get("p", 1.0) for k, v in wyn.items()})
    for k, v in wyn.items():
        h, z = v["historia"], v["teraz_sejf"]
        v["przewaga"] = bool(ok[k] and h.get("srednio_proc", -1) > h.get("dryf_proc", 0) and z.get("srednio_proc", -1) > 0)
    if oficjalnie:
        sejf.otworz("mniej_popularne: 3 reguły dzienne na krypto spoza top 10 i niszowych ETF", "mniej_popularne/REGULA.md",
                    sorted(daty_sejfu), sorted(daty_sejfu))
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1, default=str)
    return wyn


if __name__ == "__main__":
    w = main("--oficjalnie" in sys.argv)
    for k, v in w.items():
        print(k, "PRZEWAGA" if v["przewaga"] else "-", json.dumps(v["historia"], ensure_ascii=False, default=str))
        print("   teraz:", json.dumps(v["teraz_sejf"], ensure_ascii=False, default=str))
