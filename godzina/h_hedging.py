"""H: currency-hedged world equity in the 25/35/40 plan (rule: godzina/REGULA.md H)."""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("pr", os.path.join(ROOT, "plan5", "prawdziwe.py")); pr = importlib.util.module_from_spec(s); s.loader.exec_module(pr)


def main():
    rows = pr.s2.dane()
    acwi, irx = pr.s2.t.hist("ACWI"), pr.s2.t.hist("^IRX")
    days = [r["d"] for r in rows]
    A = pr.s2.t.ffill(acwi, [days[0]] + days); I = pr.s2.t.ffill(irx, days)
    prev = days[0]
    zab, zwykle = [], []
    for r in rows:
        d = r["d"]
        pln = (pr.stopa(d) - 0.3) / 100 / 252
        usd_ret = A[d] / A[prev] - 1 if A.get(prev) else 0.0
        hedge = (pr.stopa(d) - (I.get(d) or 0.0)) / 100 / 252
        zwykle.append(dict(r, XEON=pln))
        zab.append(dict(r, XEON=pln, VWCE=usd_ret + hedge))
        prev = d
    wyn = {"VWCE_z_kursem": pr.opis(zwykle), "akcje_zabezpieczone": pr.opis(zab)}
    json.dump(wyn, open(os.path.join(HERE, "h_wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, v)


if __name__ == "__main__":
    main()
