"""D: block bootstrap of 5-year paths (rule: godzina/REGULA.md D)."""
import importlib.util, json, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("pr", os.path.join(ROOT, "plan5", "prawdziwe.py")); pr = importlib.util.module_from_spec(s); s.loader.exec_module(pr)


def main(sciezek=5000, blok=63, dni=1260):
    rows = [dict(r, XEON=(pr.stopa(r["d"]) - 0.3) / 100 / 252) for r in pr.s2.dane()]
    rnd = random.Random(7)
    paths = []
    for _ in range(sciezek):
        p = []
        while len(p) < dni:
            st_ = rnd.randrange(0, len(rows) - blok); p.extend(rows[st_:st_ + blok])
        paths.append(p[:dni])
    wyn = {}
    for akc in (0.20, 0.25, 0.30, 0.35):
        w = {"VWCE": akc, "TBSP": (1 - akc) * 35 / 75, "XEON": (1 - akc) * 40 / 75}
        konce, spadki = [], []
        for p in paths:
            wart, jedn, sz, dd = 0.0, 1.0, 1.0, 0.0
            for d, r in enumerate(p):
                if d % 21 == 0:
                    wart += 500
                ret = sum(w[k] * r[k] for k in w)
                wart *= 1 + ret; jedn *= 1 + ret; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
            konce.append(wart); spadki.append(dd)
        konce.sort(); spadki.sort()
        wyn["%d" % round(100 * akc)] = {"szansa_spadku_ponad_10proc": round(100 * sum(x < -0.10 for x in spadki) / sciezek, 2),
                                         "spadek_1_na_20_proc": round(100 * spadki[sciezek // 20], 1), "mediana_zl": round(konce[sciezek // 2]),
                                         "zly_1_na_20_zl": round(konce[sciezek // 20])}
        print(round(100 * akc), wyn["%d" % round(100 * akc)])
    ok = [int(k) for k, v in wyn.items() if v["szansa_spadku_ponad_10proc"] < 5]
    wyn["pulap_z_zapasem_proc"] = max(ok) if ok else None
    print("pułap", wyn["pulap_z_zapasem_proc"])
    json.dump(wyn, open(os.path.join(HERE, "d_wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
