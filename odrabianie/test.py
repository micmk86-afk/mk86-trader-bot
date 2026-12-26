"""R1-R3: recovering losses after crashes (rule: odrabianie/REGULA.md)."""
import importlib.util, json, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(ROOT, "pol50", "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)


def wspolne(*ser):
    ks = sorted(set.intersection(*[set(x) for x in ser])); return ks, [[x[k] for k in ks] for x in ser]


def portfel(a, b, wa, rebal, ks):
    eq, ua, ub, kw = [], wa / a[0], (1 - wa) / b[0], None
    for i in range(len(a)):
        v = ua * a[i] + ub * b[i]
        q = (ks[i].year, (ks[i].month - 1) // 3)
        if rebal and kw is not None and q != kw:
            obrot = abs(ua * a[i] - wa * v); v -= 0.001 * obrot
            ua, ub = wa * v / a[i], (1 - wa) * v / b[i]
        kw = q; eq.append(v)
    return eq


def bessy(c):
    out, sz, dno = [], 0, None
    for i in range(len(c)):
        if c[i] > c[sz]:
            if dno is not None and c[dno] <= 0.8 * c[sz]:
                out.append((sz, dno))
            sz, dno = i, None
        elif dno is None or c[i] < c[dno]:
            dno = i
    if dno is not None and c[dno] <= 0.8 * c[sz]:
        out.append((sz, dno))
    return out


def odrob(eq, a0, a1):
    # portfolio peak at or before stock trough, then recovery
    sz = max(range(0, a1 + 1), key=lambda i: eq[i]) if True else 0
    sz = max(range(max(0, a0 - 60), a1 + 1), key=lambda i: eq[i])
    dno = min(range(sz, a1 + 260 if a1 + 260 < len(eq) else len(eq)), key=lambda i: eq[i])
    j = next((m for m in range(dno, len(eq)) if eq[m] >= eq[sz]), None)
    return round(100 * (eq[dno] / eq[sz] - 1), 1), (j - sz) if j else None


def maks_spadek(eq):
    sz, m = eq[0], 0
    for v in eq:
        sz = max(sz, v); m = min(m, v / sz - 1)
    return m


def boot(a, b, wa, rebal, n=2000, blok=63):
    ra = [a[i + 1] / a[i] for i in range(len(a) - 1)]; rb = [b[i + 1] / b[i] for i in range(len(b) - 1)]
    rnd = random.Random(7); wyn = []
    for _ in range(n):
        idx = []
        while len(idx) < len(ra):
            st_ = rnd.randrange(len(ra) - blok); idx += range(st_, st_ + blok)
        pa, pb = [1.0], [1.0]
        for i in idx[:len(ra)]:
            pa.append(pa[-1] * ra[i]); pb.append(pb[-1] * rb[i])
        if rebal:   # quarterly approx: every 63 steps
            eq, ua, ub = [], wa, 1 - wa
            for i in range(len(pa)):
                v = ua * pa[i] + ub * pb[i]; eq.append(v)
                if i % 63 == 0 and i:
                    ua, ub = wa * v / pa[i], (1 - wa) * v / pb[i]
        else:
            eq = [wa * x + (1 - wa) * y for x, y in zip(pa, pb)]
        wyn.append(maks_spadek(eq))
    wyn.sort(); return [round(100 * wyn[int(p * n)], 1) for p in (0.05, 0.5, 0.95)]


def badaj(nazwa, ks, a, b):
    P = {"A_100_akcji": portfel(a, b, 1.0, False, ks), "B_60_40_bez": portfel(a, b, 0.6, False, ks),
         "C_60_40_przywracanie": portfel(a, b, 0.6, True, ks), "D_25_75_przywracanie": portfel(a, b, 0.25, True, ks)}
    W = {"bessy": []}
    for a0, a1 in bessy(a):
        e = {"szczyt": ks[a0].isoformat(), "dno": ks[a1].isoformat(), "akcje_proc": round(100 * (a[a1] / a[a0] - 1), 1)}
        for k, eq in P.items():
            sp, cz = odrob(eq, a0, a1); e[k] = {"spadek_proc": sp, "sesji_do_odrobienia": cz}
        k2 = min(a1 + 504, len(a) - 1)
        e["R2_premia_C_minus_B_pkt"] = round(100 * (P["C_60_40_przywracanie"][k2] / P["C_60_40_przywracanie"][a0] - P["B_60_40_bez"][k2] / P["B_60_40_bez"][a0]), 1)
        # R3 deposits from stock peak
        for k in ("A_100_akcji", "D_25_75_przywracanie"):
            eq, jedn, wpl, mies = P[k], 0.0, 0.0, None
            for m, i in enumerate(range(a0, len(eq), 21)):
                jedn += 500 / eq[i]; wpl += 500
                if m > 0 and jedn * eq[i] >= wpl and mies is None and i > a1:
                    mies = m; break
                if m > 0 and jedn * eq[i] < wpl:
                    mies = None
            e["R3_" + k + "_mies_do_wartosc_ge_wplaty"] = mies
        W["bessy"].append(e)
    W["R2_zaliczony"] = bool(W["bessy"]) and all(e["R2_premia_C_minus_B_pkt"] > 0 for e in W["bessy"])
    W["bootstrap_maks_spadek_5_50_95"] = {"A": boot(a, b, 1.0, False), "C": boot(a, b, 0.6, True), "D": boot(a, b, 0.25, True)}
    print(nazwa, json.dumps(W, ensure_ascii=False))
    return W


spy, ief, acwi, usd = t.yahoo("SPY"), t.yahoo("IEF"), t.yahoo("ACWI"), t.yahoo("PLN=X")
ks, (a, b) = wspolne(spy, ief)
WW = {"USD_SPY_IEF": badaj("USD", ks, a, b)}
ks2, (x, y, z) = wspolne(acwi, ief, usd)
WW["PLN_ACWI_IEF"] = badaj("PLN", ks2, [p * q for p, q in zip(x, z)], [p * q for p, q in zip(y, z)])
json.dump(WW, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
