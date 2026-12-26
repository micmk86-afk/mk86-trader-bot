"""L: bonds vs cash in the safe 75% (rule: godzina/REGULA.md L)."""
import importlib.util, json, os, random, statistics as st
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("k", os.path.join(HERE, "k_jak_bot.py")); k = importlib.util.module_from_spec(s); s.loader.exec_module(k)
j = k.j


def dane():
    pr = j.pr; rows0 = pr.s2.dane(); dn = Counter(r["d"].strftime("%Y-%m") for r in rows0)
    out = []
    for r in rows0:
        m = r["d"].strftime("%Y-%m"); z = j.mies_zwrot(m)
        out.append(dict(r, XEON=(pr.stopa(r["d"]) - 0.3) / 100 / 252, TBSP=(1 + z) ** (1 / dn[m]) - 1 if z is not None else r["TBSP"]))
    return out


def main():
    rows = dane()
    rnd = random.Random(7); paths = []
    for _ in range(5000):
        p = []
        while len(p) < 1260:
            a = rnd.randrange(0, len(rows) - 63); p.extend(rows[a:a + 63])
        paths.append(p[:1260])
    wyn = {}
    for tb in (15, 25, 35, 45, 55, 65):
        k.W = {"VWCE": 0.25, "TBSP": tb / 100, "XEON": (75 - tb) / 100}
        hist = [k.okno(rows, s) for s in range(0, len(rows) - 1260, 21)]
        sc = [k.okno(p, 0) for p in paths]
        wyn[str(tb)] = {"historia_okien_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in hist) / len(hist), 1),
                        "historia_najwiekszy_spadek_proc": round(100 * min(x[1] for x in hist), 1),
                        "sciezki_szansa_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in sc) / len(sc), 1),
                        "sciezki_mediana_zl": round(st.median(x[0] for x in sc)), "historia_mediana_zl": round(st.median(x[0] for x in hist))}
        print("ETFBTBSP", tb, wyn[str(tb)])
    ok = [int(t) for t, v in wyn.items() if v["sciezki_szansa_ponad_10proc"] < 5 and v["historia_okien_ponad_10proc"] == 0]
    wyn["wybor_ETFBTBSP_proc"] = max(ok, key=lambda t: wyn[str(t)]["sciezki_mediana_zl"]) if ok else None
    print("wybór", wyn["wybor_ETFBTBSP_proc"])
    json.dump(wyn, open(os.path.join(HERE, "l_wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
