"""A: largest equity share with no 5-year window over a 10% fall (rule: godzina/REGULA.md)."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("pr", os.path.join(ROOT, "plan5", "prawdziwe.py")); pr = importlib.util.module_from_spec(s); s.loader.exec_module(pr)
p6 = pr.p6


def okno(rows, start, akc, cel_zm):
    wart, jedn, sz, dd, wr = 0.0, 1.0, 1.0, 0.0, 0.0
    w = None
    for d in range(p6.OKNO):
        i = start + d; r = rows[i]
        if d % p6.MIES == 0:
            a = akc
            if cel_zm:
                x = [rows[j]["VWCE"] for j in range(max(0, i - 63), i)]
                zm = st.pstdev(x) * math.sqrt(252) if len(x) > 20 else 0.15
                a = akc * min(1.0, cel_zm / zm) if zm > 0 else akc
            reszta = 1 - akc
            w = {"VWCE": a, "TBSP": reszta * 35 / 75, "XEON": reszta * 40 / 75 + (akc - a)}
            wart += p6.WPLATA
            wr = wr * pr.inflacja_mies(r["d"]) + p6.WPLATA
        ret = sum(w[k] * r[k] for k in w)
        wart *= 1 + ret; jedn *= 1 + ret; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
    return wart, dd, wart / wr - 1


def opis(rows, akc, cel):
    w = [okno(rows, s, akc, cel) for s in range(0, len(rows) - p6.OKNO, p6.MIES)]
    k = [x[0] for x in w]
    return {"akcje_proc": round(100 * akc), "okien_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in w) / len(w), 1),
            "najwiekszy_spadek_proc": round(100 * min(x[1] for x in w), 1), "mediana_zl": round(st.median(k)), "najgorszy_zl": round(min(k)),
            "realnie_mediana_proc": round(100 * st.median(x[2] for x in w), 1), "okien_realnie_na_minusie_proc": round(100 * sum(x[2] < 0 for x in w) / len(w), 1)}


def main():
    rows = [dict(r, XEON=(pr.stopa(r["d"]) - 0.3) / 100 / 252) for r in pr.s2.dane()]
    wyn = {}
    for nazwa, cel in (("staly", None), ("cel_zmiennosci_15", 0.15)):
        wyn[nazwa] = [opis(rows, a / 100, cel) for a in range(20, 65, 5)]
        ok = [x["akcje_proc"] for x in wyn[nazwa] if x["okien_ponad_10proc"] == 0]
        wyn[nazwa + "_najwiecej_akcji_bez_przekroczen"] = max(ok) if ok else None
    json.dump(wyn, open(os.path.join(HERE, "a_wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        if isinstance(v, list):
            print(k); [print("  ", x) for x in v]
        else:
            print(k, v)


if __name__ == "__main__":
    main()
