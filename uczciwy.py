"""One fair-test toolkit for every new idea (2.4, 2.7, 2.9): the same rules each time.

    import uczciwy
    w = uczciwy.ocen("nazwa", wyniki=[(dzien, R), ...], wszystkie=[(dzien, R), ...], prob=1, plik="x/WYNIKI.md")
    print(w["tekst"])   # verdict with the interval from whole days, the monkey benchmark and the multiple-testing bar

Rule of thumb it enforces: the rule is written before computing (REGULA.md next to the test), costs are in R,
the interval resamples whole days, a monkey picks the same number of trades at random, and the more tries the
registry holds, the stricter the bar (Bonferroni on the tries of this test). ocen(..., dopisz=True) adds the entry.
"""
import datetime as dt, json, os, random, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))


def przedzial_dni(ts, poziom=0.95, boots=4000, seed=5):
    by = {}
    for d, r in ts:
        by.setdefault(d, []).append(r)
    dni = list(by)
    if len(dni) < 5:
        return None, None
    rnd = random.Random(seed); ms = []
    for _ in range(boots):
        pick = [by[rnd.choice(dni)] for _ in dni]
        ms.append(sum(map(sum, pick)) / sum(map(len, pick)))
    ms.sort()
    a = (1 - poziom) / 2
    return ms[int(a * boots)], ms[int((1 - a) * boots) - 1]


def malpa(wszystkie, k, n=2000, seed=7):
    """Share of random picks of k trades that did at least as well, and their median."""
    rs = [r for _, r in wszystkie]
    if not k or k > len(rs):
        return None, None
    rnd = random.Random(seed)
    m = sorted(st.fmean(rnd.sample(rs, k)) for _ in range(n))
    return m, m[len(m) // 2]


def ocen(nazwa, wyniki, wszystkie=None, prob=1, plik="", dopisz=False):
    poziom = 1 - 0.05 / max(1, prob)
    m = st.fmean(r for _, r in wyniki) if wyniki else float("nan")
    lo, hi = przedzial_dni(wyniki, poziom)
    L = ["%s: %d transakcji, średnio %+.3fR [%.1f%%: %s; %s]" % (
        nazwa, len(wyniki), m, 100 * poziom, "%+.3f" % lo if lo is not None else "–", "%+.3f" % hi if hi is not None else "–")]
    ok = lo is not None and m > 0 and lo > 0
    if wszystkie:
        ms, med = malpa(wszystkie, len(wyniki))
        if ms:
            lepsza = sum(1 for x in ms if x >= m) / len(ms)
            L.append("Małpa (losowe %d): mediana %+.3fR, lepsza w %.0f%% losowań" % (len(wyniki), med, 100 * lepsza))
            ok = ok and lepsza < 0.05
    L.append("→ %s" % ("ZALICZONE (najpierw papier)" if ok else "NIEZALICZONE"))
    if dopisz:
        p = os.path.join(HERE, "rejestr.json")
        r = json.load(open(p))
        r.append({"data": dt.date.today().isoformat(), "co": nazwa, "prob": int(prob), "wynik": "tak" if ok else "nie",
                  "plik": plik})
        json.dump(r, open(p, "w"), ensure_ascii=False, indent=1)
    return {"ok": ok, "sredni_R": m, "od": lo, "do": hi, "tekst": "\n".join(L)}
