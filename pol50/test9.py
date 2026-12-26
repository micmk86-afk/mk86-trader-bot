"""P9: -50% stocks with vs without profits (rule: pol50/REGULA.md, dopisek 5)."""
import datetime as dt, importlib.util, json, os, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("t", os.path.join(HERE, "test.py")); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
UA = {"User-Agent": "research-bot contact@example.com"}; CACHE = "/tmp/sec_cache"; os.makedirs(CACHE, exist_ok=True)


def sec(url, name):
    f = os.path.join(CACHE, name)
    if not os.path.exists(f):
        open(f, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()); time.sleep(0.2)
    return json.load(open(f))


tick = {v["ticker"]: v["cik_str"] for v in sec("https://www.sec.gov/files/company_tickers.json", "tickers.json").values()}


def roczne(cik):
    d = sec("https://data.sec.gov/api/xbrl/companyfacts/CIK%010d.json" % cik, "cf%d.json" % cik)["facts"]; out = []
    for tax, tag in (("us-gaap", "NetIncomeLoss"), ("ifrs-full", "ProfitLoss")):
        for unit in (d.get(tax, {}).get(tag, {}).get("units", {}) or {}).values():
            out += [(dt.date.fromisoformat(x["filed"]), dt.date.fromisoformat(x["end"]), x["val"]) for x in unit
                    if x.get("fp") == "FY" and x.get("form") in ("10-K", "20-F") and "start" in x
                    and 300 < (dt.date.fromisoformat(x["end"]) - dt.date.fromisoformat(x["start"])).days < 400]
    return out


grupy = {"z_zyskiem": [], "ze_strata": []}; brak = []
for sym in t.GRUPY["spolki USA"].split():
    if sym not in tick:
        brak.append(sym); continue
    try:
        fakty = roczne(tick[sym])
    except Exception as e:
        brak.append(sym + ":" + type(e).__name__); continue
    d = t.yahoo(sym); ks = sorted(d); c = [d[k] for k in ks]
    for e in t.p1(c, 252):
        if "3" not in e:
            continue
        dzien = ks[e["i"]]; zn = [f for f in fakty if f[0] < dzien]
        if not zn:
            continue
        ost = max(zn, key=lambda f: (f[1], f[0]))
        r3, los = e["3"]
        grupy["z_zyskiem" if ost[2] > 0 else "ze_strata"].append({"spolka": sym, "data": dzien.isoformat(), "zysk_netto_mln": round(ost[2] / 1e6),
                                                                  "po_3_latach_proc": round(100 * r3, 1), "przewaga_pkt": round(100 * (r3 - los), 1)})
W = {"brak_danych": brak}
for g, L in grupy.items():
    W[g] = {"sygnalow": len(L), "proc_na_plus": round(100 * sum(x["po_3_latach_proc"] > 0 for x in L) / len(L), 1) if L else None,
            "mediana_przewagi_pkt": st.median(x["przewaga_pkt"] for x in L) if L else None, "lista": L}
z, s_ = W["z_zyskiem"], W["ze_strata"]
W["zaliczony"] = bool(z["sygnalow"] and z["proc_na_plus"] >= 60 and z["mediana_przewagi_pkt"] > 0 and
                      (not s_["sygnalow"] or (s_["proc_na_plus"] < z["proc_na_plus"] and s_["mediana_przewagi_pkt"] < z["mediana_przewagi_pkt"])))
json.dump(W, open(os.path.join(HERE, "wynik9.json"), "w"), ensure_ascii=False, indent=1)
for g in grupy:
    print(g, {k: v for k, v in W[g].items() if k != "lista"}); [print("  ", x) for x in W[g]["lista"]]
print("brak:", brak, "zaliczony:", W["zaliczony"])
