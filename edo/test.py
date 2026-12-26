"""EDO in IKE, 500 zl monthly for 5 years, early redemption at the end (rule: edo/REGULA.md)."""
import json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
cpi = {int(k): v / 100 - 1 for k, v in json.load(open(os.path.join(ROOT, "dane", "inflacja_pl_gus.json")))["rok"].items()}
cpi.setdefault(2026, cpi[max(cpi)])     # 2026 not published yet: as 2025 (same as plan5)
MARZA, OPLATA = 0.02, 3.0


def okno(rok0):
    mies = [(rok0 + m // 12, m % 12) for m in range(60)]
    wart, nominal, real_wplaty = 0.0, 0, 0.0
    obligacje = []                         # (month index bought, units of 100 zl)
    for i, _ in enumerate(mies):
        obligacje.append(i)
    for i in obligacje:
        v = 100.0
        for r, _ in mies[i:]:
            v *= (1 + cpi[r] + MARZA) ** (1 / 12)
        odsetki = v - 100
        wart += 5 * (v - min(OPLATA, odsetki))
        nominal += 500
        infl = 1.0
        for r, _ in mies[i:]:
            infl *= (1 + cpi[r]) ** (1 / 12)
        real_wplaty += 500 * infl
    return round(wart), round(100 * (wart / real_wplaty - 1), 1)


wyn = {r: okno(r) for r in range(2008, 2023)}
w = {"okna": {str(k): {"koncowa_zl": v[0], "realnie_proc": v[1]} for k, v in wyn.items()},
     "mediana_zl": st.median(v[0] for v in wyn.values()), "najgorsze_zl": min(v[0] for v in wyn.values()),
     "realnie_mediana_proc": st.median(v[1] for v in wyn.values()), "realnie_na_minusie": sum(v[1] < 0 for v in wyn.values()),
     "najwiekszy_spadek_proc": 0.0, "plan_25_35_40_mediana_zl": 33976, "plan_realnie_mediana_proc": 7.7}
w["zaliczony"] = w["mediana_zl"] >= w["plan_25_35_40_mediana_zl"]
json.dump(w, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in w.items() if k != "okna"})); print(json.dumps(w["okna"]))
