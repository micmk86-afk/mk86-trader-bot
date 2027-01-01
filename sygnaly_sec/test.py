"""Three SEC/price signals on US IPOs. Rule: sygnaly_sec/REGULA.md.
python3 sygnaly_sec/test.py [--oficjalnie]   Information, not investment advice.
"""
import concurrent.futures as cf, csv, datetime as dt, importlib.util, json, math, os, re, statistics as st, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import koszty, sejf, wiadomosci as W

_s = importlib.util.spec_from_file_location("deb", os.path.join(HERE, "..", "debiuty", "test.py"))
deb = importlib.util.module_from_spec(_s); _s.loader.exec_module(deb)
K = koszty.strona("USD", "akcje")
ROCZNE = {"10-K", "20-F", "10-K/A", "20-F/A"}


def tstat(a):
    return st.fmean(a) / (st.stdev(a) / math.sqrt(len(a))) if len(a) > 2 and st.stdev(a) > 0 else 0.0


def welch(a, b):
    if len(a) < 3 or len(b) < 3:
        return None
    ma, mb = st.fmean(a), st.fmean(b)
    t = (ma - mb) / math.sqrt(st.variance(a) / len(a) + st.variance(b) / len(b))
    return {"z_zdarzeniem": len(a), "bez": len(b), "srednio_z_proc": round(100 * ma, 1), "srednio_bez_proc": round(100 * mb, 1),
            "roznica_proc": round(100 * (ma - mb), 1), "t": round(t, 2),
            "gorzej_od_indeksu_z_proc": round(100 * sum(x < 0 for x in a) / len(a)),
            "gorzej_od_indeksu_bez_proc": round(100 * sum(x < 0 for x in b) / len(b))}


def _get(url, n=None):
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=W.UA), timeout=60) as f:
                return f.read(n) if n else f.read()
        except Exception:
            time.sleep(2)
    return b""


def sec_rows(c):
    j = json.loads(_get("https://data.sec.gov/submissions/CIK%010d.json" % c) or b"{}")
    if not j:
        return []
    bloki = [j["filings"]["recent"]] + [json.loads(_get("https://data.sec.gov/submissions/" + f["name"]) or b"{}") for f in j["filings"].get("files", [])]
    out = []
    for r in bloki:
        if not r:
            continue
        for d, f, a, p in zip(r["filingDate"], r["form"], r["accessionNumber"], r["primaryDocument"]):
            out.append((dt.date.fromisoformat(d), f, a, p))
    return out


def zakup_zarzadu(c, rows, d0):
    for d, f, a, p in sorted(rows):
        if f != "4" or not (d0 <= d <= d0 + dt.timedelta(days=365)):
            continue
        xml = _get("https://www.sec.gov/Archives/edgar/data/%d/%s/%s" % (c, a.replace("-", ""), p.split("/")[-1]))
        time.sleep(0.12)
        if re.search(rb"<transactionCode>\s*P\s*</transactionCode>", xml):
            return True
    return False


def going_concern(c, rows, d0):
    for d, f, a, p in sorted(rows):
        if f in ROCZNE and d0 < d <= d0 + dt.timedelta(days=365):
            txt = _get("https://www.sec.gov/Archives/edgar/data/%d/%s/%s" % (c, a.replace("-", ""), p)).lower()
            return bool(re.search(rb"substantial\s+doubt[^.]{0,200}going\s+concern", txt))
    return None


def scalenie(sym, d0):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=5y&interval=1d&events=split" % sym
    try:
        r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    except Exception:
        return False
    for s in (r.get("events", {}).get("splits") or {}).values():
        d = dt.datetime.fromtimestamp(s["date"], dt.timezone.utc).date()
        if s["numerator"] < s["denominator"] and d0 <= d <= d0 + dt.timedelta(days=365):
            return True
    return False


def main(oficjalnie=False):
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "..", "debiuty5", "tabela.csv"))) if r["rynek"] == "USA"]
    spy = deb.wykres("SPY")["ser"]
    W.cik("AAPL")

    def jedna(r):
        d0 = dt.date.fromisoformat(r["debiut"])
        w = deb.wykres(r["ticker"])
        if not w:
            return None
        ser = w["ser"]
        o = {"ticker": r["ticker"], "wynik_proc": float(r["wynik_proc"])}
        # T1 lock-up window
        a, b = d0 + dt.timedelta(days=170), d0 + dt.timedelta(days=190)
        if ser[-1][0] >= b and ser[0][0] <= a + dt.timedelta(days=5):
            ca, cb = deb.cena_w(ser, a), deb.cena_w(ser, b)
            sa, sb = deb.cena_w(spy, a), deb.cena_w(spy, b)
            if ca and cb and sa and sb:
                o["lockup"] = cb / ca - sb / sa
        if len(ser) >= 350:
            d300, c300 = ser[300]; dk, ck = ser[-1]
            i0, i1 = deb.cena_w(spy, d300), deb.cena_w(spy, dk)
            if i0 and i1:
                o["potem"] = (1 - K) ** 2 * ck / c300 - 1 - (i1 / i0 - 1)
        c = W.cik(r["ticker"])
        if c:
            sr = sec_rows(c)
            o["zakup"] = zakup_zarzadu(c, sr, d0)
            o["going_concern"] = going_concern(c, sr, d0)
        o["scalenie"] = scalenie(r["ticker"], d0)
        return o

    with cf.ThreadPoolExecutor(6) as ex:
        dane = [x for x in ex.map(jedna, rows) if x]
    lk = [x["lockup"] for x in dane if "lockup" in x]
    T1 = {"spolek": len(lk), "srednio_wobec_spy_proc": round(100 * st.fmean(lk), 2), "t": round(tstat(lk), 2),
          "gorzej_od_spy_proc": round(100 * sum(x < 0 for x in lk) / len(lk))}
    p = [x for x in dane if "potem" in x]
    T2 = welch([x["potem"] for x in p if x.get("zakup")], [x["potem"] for x in p if "zakup" in x and not x["zakup"]])
    T3 = welch([x["potem"] for x in p if x["scalenie"]], [x["potem"] for x in p if not x["scalenie"]])
    T3b = welch([x["potem"] for x in p if x.get("going_concern")], [x["potem"] for x in p if x.get("going_concern") is False])
    out = {"spolek": len(dane), "T1_lockup": T1, "T2_zakupy_zarzadu": T2, "T3_scalenie": T3, "T3b_going_concern_opis": T3b,
           "przechodzi": {"T1": abs(T1["t"]) > 2.9, "T2": bool(T2 and T2["t"] > 2.9), "T3": bool(T3 and T3["t"] < -2.9)}}
    json.dump(out, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if oficjalnie:
        sejf.otworz("sygnaly_sec: lock-up, zakupy zarządu, scalenie akcji", "sygnaly_sec/REGULA.md", [dt.date(2022, 1, 1)], [0])


if __name__ == "__main__":
    main("--oficjalnie" in sys.argv)
