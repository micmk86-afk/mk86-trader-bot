"""K: the plan exactly as the bot runs it (ike.plan_zakupu: each deposit split in proportion to the shortfalls, never selling),
with Polish bonds from 10y yields and ETFBCASH at the real NBP rate. Description only."""
import importlib.util, json, os, statistics as st
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("j", os.path.join(HERE, "j_obligacje_pl.py")); j = importlib.util.module_from_spec(s); s.loader.exec_module(j)
W = {"VWCE": 0.25, "TBSP": 0.35, "XEON": 0.40}


def okno(rows, start):
    wart = {k: 0.0 for k in W}; jedn, sz, dd = 1.0, 1.0, 0.0
    for d in range(1260):
        r = rows[start + d]
        if d % 21 == 0:
            suma = sum(wart.values()) + 500
            brak = {k: max(0.0, suma * W[k] - wart[k]) for k in W}; b = sum(brak.values())
            for k in W:
                wart[k] += 500 * (brak[k] / b if b > 0 else W[k])
        przed = sum(wart.values())
        for k in W:
            wart[k] *= 1 + r[k]
        po = sum(wart.values()); jedn *= po / przed; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
    return sum(wart.values()), dd


def main():
    pr = j.pr; rows0 = pr.s2.dane(); dn = Counter(r["d"].strftime("%Y-%m") for r in rows0)
    rows = []
    for r in rows0:
        m = r["d"].strftime("%Y-%m"); z = j.mies_zwrot(m)
        rows.append(dict(r, XEON=(pr.stopa(r["d"]) - 0.3) / 100 / 252, TBSP=(1 + z) ** (1 / dn[m]) - 1 if z is not None else r["TBSP"]))
    w = [okno(rows, s) for s in range(0, len(rows) - 1260, 21)]
    k = [x[0] for x in w]
    wyn = {"okien": len(w), "okien_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in w) / len(w), 1),
           "okien_ponad_9proc": round(100 * sum(x[1] < -0.09 for x in w) / len(w), 1),
           "najwiekszy_spadek_proc": round(100 * min(x[1] for x in w), 1), "mediana_zl": round(st.median(k)), "najgorszy_zl": round(min(k))}
    json.dump(wyn, open(os.path.join(HERE, "k_wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(wyn)


if __name__ == "__main__":
    main()
