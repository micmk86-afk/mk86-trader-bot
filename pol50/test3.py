"""P3/P4: what drives crashes and gains (S&P 500 monthly 1990-2026) and turning it into a rule (rule: pol50/REGULA.md)."""
import importlib.util, json, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
sp, vix, irx, tnx = t.yahoo("^GSPC"), t.yahoo("^VIX"), t.yahoo("^IRX"), t.yahoo("^TNX")
dni = sorted(x for x in sp if x.year >= 1989)
# month-end samples
kon = [d for i, d in enumerate(dni) if i + 1 == len(dni) or dni[i + 1].month != d.month]
idx = {d: i for i, d in enumerate(dni)}
c = [sp[d] for d in dni]


def last(ser, d):
    ks = [k for k in ser if k <= d]
    return ser[max(ks)] if ks else None


rows = []
for d in kon:
    i = idx[d]
    if i < 260 or i + 252 >= len(c):
        continue
    przod = c[i + 252] / c[i] - 1
    krach = any(c[j] <= 0.8 * max(c[i:j + 1]) for j in range(i, i + 252))
    r = [math.log(c[m] / c[m - 1]) for m in range(i - 20, i + 1)]
    v, ir, ir12, tn = last(vix, d), last(irx, d), last(irx, dni[i - 252]), last(tnx, d)
    rows.append({"d": d, "przod": przod, "krach": krach,
                 "a_wzrost12m": c[i] / c[i - 252] - 1, "b_od_szczytu": c[i] / max(c[:i + 1]) - 1,
                 "c_zmiennosc1m": st.pstdev(r) * math.sqrt(252), "d_vix": v,
                 "e_zmiana_stop12m": (ir - ir12) if ir is not None and ir12 is not None else None,
                 "f_krzywa": (tn - ir) if tn is not None and ir is not None else None,
                 "g_cena_sma200": c[i] / (sum(c[i - 199:i + 1]) / 200) - 1})
CZ = ["a_wzrost12m", "b_od_szczytu", "c_zmiennosc1m", "d_vix", "e_zmiana_stop12m", "f_krzywa", "g_cena_sma200"]


def kwintyle(rs, f):
    rs = sorted([r for r in rs if r[f] is not None], key=lambda r: r[f]); n = len(rs)
    return [rs[k * n // 5:(k + 1) * n // 5] for k in range(5)]


def tstat(a, b):
    # non-overlapping: every 12th month
    a, b = a[::12], b[::12]
    if len(a) < 3 or len(b) < 3:
        return 0.0
    se = math.sqrt(st.pvariance(a) / len(a) + st.pvariance(b) / len(b)) or 1e-9
    return (st.fmean(b) - st.fmean(a)) / se


W = {}
for f in CZ:
    q = kwintyle(rows, f)
    gr = [{"od": round(g[0][f], 3), "do": round(g[-1][f], 3), "nast_12m_proc": round(100 * st.fmean(r["przod"] for r in g), 1),
           "krach_20_w_12m_proc": round(100 * sum(r["krach"] for r in g) / len(g), 0)} for g in q]
    tt = tstat([r["przod"] for r in q[0]], [r["przod"] for r in q[4]])
    pol = []
    for a, b in (("1990", "2008"), ("2008", "2027")):
        qq = kwintyle([r for r in rows if a <= r["d"].isoformat() < b], f)
        pol.append(st.fmean(r["przod"] for r in qq[4]) - st.fmean(r["przod"] for r in qq[0]))
    W[f] = {"grupy_od_niskiej_do_wysokiej": gr, "t_skrajne": round(tt, 2), "roznica_1990_2008_pkt": round(100 * pol[0], 1), "roznica_2008_2026_pkt": round(100 * pol[1], 1),
            "dziala": abs(tt) > 2.7 and pol[0] * pol[1] > 0}
    print(f, json.dumps(W[f]))
json.dump(W, open(os.path.join(HERE, "p3_wynik.json"), "w"), indent=1)
