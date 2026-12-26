"""Polish market in global crashes (rule: krach_pl/REGULA.md)."""
import importlib.util, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("t", os.path.join(ROOT, "pol50", "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
sp = t.yahoo("^GSPC"); ks = sorted(k for k in sp if k.year >= 1995); c = [sp[k] for k in ks]
bessy, sz, dno = [], 0, None
for i in range(len(c)):
    if c[i] > c[sz]:
        if dno is not None and c[dno] <= 0.8 * c[sz]:
            bessy.append((ks[sz], ks[dno]))
        sz, dno = i, None
    elif dno is None or c[i] < c[dno]:
        dno = i
if dno is not None and c[dno] <= 0.8 * c[sz]:
    bessy.append((ks[sz], ks[dno]))
wig = json.load(open(os.path.join(ROOT, "gpw", "wig_miesieczny.json")))["miesiace"]
rent = json.load(open(os.path.join(ROOT, "dane", "rentownosc_pl_10l.json")))["miesiac"]


def mies(ser_m, d):
    k = "%d-%02d" % (d.year, d.month); return ser_m.get(k)


def cena(ser, d):
    kk = [x for x in ser if x <= d]; return ser[max(kk)] if kk else None


usd, eur, acwi, w20 = t.yahoo("PLN=X"), t.yahoo("EURPLN=X"), t.yahoo("ACWI"), t.yahoo("ETFBW20TR.WA")
W = []
for a, b in bessy:
    e = {"szczyt": a.isoformat(), "dno": b.isoformat(), "SP500_usd_proc": round(100 * (sp[b] / sp[a] - 1), 1)}
    ua, ub = cena(usd, a), cena(usd, b)
    if ua and ub:
        e["SP500_w_zl_proc"] = round(100 * (sp[b] * ub / (sp[a] * ua) - 1), 1); e["USDPLN_proc"] = round(100 * (ub / ua - 1), 1)
    ea, eb = cena(eur, a), cena(eur, b)
    if ea and eb:
        e["EURPLN_proc"] = round(100 * (eb / ea - 1), 1)
    wa, wb = mies(wig, a), mies(wig, b)
    if wa and wb:
        e["WIG_proc_miesiecznie"] = round(100 * (wb / wa - 1), 1)
    ra, rb = mies(rent, a), mies(rent, b)
    if ra and rb:
        e["rentownosc_PL10_zmiana_pkt"] = round(rb - ra, 2)
    aa, ab = cena(acwi, a), cena(acwi, b)
    if aa and ab and ua and ub and a.year >= 2008:
        e["akcje_swiata_w_zl_proc"] = round(100 * (ab * ub / (aa * ua) - 1), 1)
    xa, xb = cena(w20, a), cena(w20, b)
    if xa and xb and a.year >= 2019:
        e["WIG20TR_proc"] = round(100 * (xb / xa - 1), 1)
    W.append(e)
json.dump(W, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
for e in W:
    print(e)
