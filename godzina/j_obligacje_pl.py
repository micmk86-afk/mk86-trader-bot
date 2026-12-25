"""J: Polish bond proxy from 10y yields instead of IEF (rule: godzina/REGULA.md J)."""
import importlib.util, json, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("pr", os.path.join(ROOT, "plan5", "prawdziwe.py")); pr = importlib.util.module_from_spec(s); s.loader.exec_module(pr)
Y = json.load(open(os.path.join(ROOT, "dane", "rentownosc_pl_10l.json")))["miesiac"]


def mies_zwrot(m):
    y, mm = int(m[:4]), int(m[5:])
    prev = "%d-%02d" % (y - (mm == 1), 12 if mm == 1 else mm - 1)
    if m not in Y or prev not in Y:
        return None
    return Y[m] / 100 / 12 - 5 * (Y[m] - Y[prev]) / 100


def main():
    rows = pr.s2.dane()
    dni_w_mies = Counter(r["d"].strftime("%Y-%m") for r in rows)
    ief, pl = [], []
    for r in rows:
        m = r["d"].strftime("%Y-%m"); z = mies_zwrot(m)
        cash = (pr.stopa(r["d"]) - 0.3) / 100 / 252
        ief.append(dict(r, XEON=cash))
        pl.append(dict(r, XEON=cash, TBSP=(1 + z) ** (1 / dni_w_mies[m]) - 1 if z is not None else r["TBSP"]))
    wyn = {"obligacje_IEF": pr.opis(ief), "obligacje_PL_z_rentownosci": pr.opis(pl)}
    json.dump(wyn, open(os.path.join(HERE, "j_wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, v)


if __name__ == "__main__":
    main()
