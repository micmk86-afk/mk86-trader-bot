"""Rerun with real data (rule: plan5/REGULA_PRAWDZIWE.md): real NBP reference rate and GUS inflation. Measures only."""
import bisect, importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("p5", os.path.join(HERE, "test.py")); p5 = importlib.util.module_from_spec(s); s.loader.exec_module(p5)
p6, s2, W = p5.p6, p5.s2, p5.W
REF = json.load(open(os.path.join(ROOT, "dane", "stopy_nbp.json")))["ref"]
CPI = json.load(open(os.path.join(ROOT, "dane", "inflacja_pl_gus.json")))["rok"]
DNI = sorted(REF)


def stopa(d):
    return REF[DNI[bisect.bisect_right(DNI, d.isoformat()) - 1]]


def inflacja_mies(d):
    return (CPI.get(str(d.year), CPI["2025"]) / 100) ** (1 / 12)     # 2026 not yet published: 2025 assumed


def okno(rows, start):
    wart = {k: 0.0 for k in W}
    jedn, sz, dd, wplaty_real = 1.0, 1.0, 0.0, 0.0
    for d in range(p6.OKNO):
        r = rows[start + d]
        if d % p6.MIES == 0:
            suma = sum(wart.values()) + p6.WPLATA
            wart = {k: W[k] * suma for k in W}       # monthly rebalancing, as in the plan
            wplaty_real = wplaty_real * inflacja_mies(r["d"]) + p6.WPLATA
        przed = sum(wart.values())
        for k in W:
            wart[k] *= 1 + r[k]
        po = sum(wart.values()); jedn *= po / przed; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
    return sum(wart.values()), dd, sum(wart.values()) / wplaty_real - 1


def opis(rows):
    w = [okno(rows, s) for s in range(0, len(rows) - p6.OKNO, p6.MIES)]
    k = [x[0] for x in w]
    return {"okien": len(w), "mediana_zl": round(st.median(k)), "najgorszy_zl": round(min(k)),
            "okien_ze_spadkiem_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in w) / len(w), 1),
            "najwiekszy_spadek_proc": round(100 * min(x[1] for x in w), 1),
            "realnie_mediana_proc": round(100 * st.median(x[2] for x in w), 1), "realnie_najgorszy_proc": round(100 * min(x[2] for x in w), 1),
            "okien_realnie_na_minusie_proc": round(100 * sum(x[2] < 0 for x in w) / len(w), 1)}


def main():
    rows = s2.dane()
    zl = [dict(r, XEON=(stopa(r["d"]) - 0.3) / 100 / 252) for r in rows]
    przybl = [dict(r, XEON=(p5.NBP[r["d"].year] - 0.3) / 100 / 252) for r in rows]
    wyn = {"XEON_euro": opis(rows), "gotowka_zl_prawdziwe_stopy": opis(zl), "gotowka_zl_przyblizone_stopy": opis(przybl)}
    json.dump(wyn, open(os.path.join(HERE, "prawdziwe.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
