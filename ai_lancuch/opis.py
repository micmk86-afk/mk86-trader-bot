"""AI supply chain: returns, drawdowns and valuation context by segment (descriptive, no trading rule).
python3 ai_lancuch/opis.py"""
import concurrent.futures as cf, datetime as dt, importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = importlib.util.spec_from_file_location("m", os.path.join(ROOT, "piec_testow", "test_bcdg.py")); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
SEG = {
    "Projektanci procesorów i chipów AI": {"NVDA": "Nvidia", "AMD": "AMD", "AVGO": "Broadcom", "QCOM": "Qualcomm", "MRVL": "Marvell", "INTC": "Intel", "ARM": "Arm"},
    "Produkcja chipów (fabryki)": {"TSM": "TSMC", "005930.KS": "Samsung", "GFS": "GlobalFoundries"},
    "Maszyny do produkcji chipów": {"ASML": "ASML", "AMAT": "Applied Materials", "LRCX": "Lam Research", "KLAC": "KLA", "TER": "Teradyne"},
    "Pamięci RAM i dyski": {"MU": "Micron (RAM)", "000660.KS": "SK Hynix (RAM)", "WDC": "Western Digital (dyski)", "STX": "Seagate (dyski)"},
    "Serwery, sieci i elektronika": {"SMCI": "Super Micro", "DELL": "Dell", "HPE": "HP Enterprise", "ANET": "Arista", "CSCO": "Cisco", "CIEN": "Ciena", "LITE": "Lumentum", "FLEX": "Flex", "JBL": "Jabil", "2317.TW": "Foxconn"},
    "Prąd i chłodzenie centrów danych": {"VRT": "Vertiv", "ETN": "Eaton", "GEV": "GE Vernova", "VST": "Vistra", "CEG": "Constellation", "NRG": "NRG"},
    "Centra danych (nieruchomości)": {"EQIX": "Equinix", "DLR": "Digital Realty"},
    "Chmura i oprogramowanie AI": {"MSFT": "Microsoft", "GOOGL": "Alphabet", "AMZN": "Amazon", "META": "Meta", "ORCL": "Oracle", "PLTR": "Palantir", "CRM": "Salesforce", "NOW": "ServiceNow", "ADBE": "Adobe"},
    "Europa": {"ASML.AS": "ASML (Amsterdam)", "IFX.DE": "Infineon", "STM": "STMicro"},
    "ETF-y (fundusze)": {"SMH": "ETF półprzewodniki SMH", "SOXX": "ETF półprzewodniki SOXX", "AIQ": "ETF AI i big data", "BOTZ": "ETF robotyka i AI", "ROBO": "ETF robotyka", "XLK": "ETF technologia USA", "ACWI": "akcje świata (porównanie)", "SPY": "S&P 500 (porównanie)"},
}
CHATGPT = "2022-11-30"


def stats(c):
    ks = sorted(c)
    if len(ks) < 200:
        return None
    def cagr(a, b):
        lat = (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days / 365.25
        return 100 * ((c[b] / c[a]) ** (1 / lat) - 1) if lat > 0.5 else None
    pre = [k for k in ks if k <= CHATGPT]; post0 = [k for k in ks if k >= CHATGPT]
    dd = 0; szczyt = 0
    for k in ks:
        szczyt = max(szczyt, c[k]); dd = min(dd, c[k] / szczyt - 1)
    rok = [k for k in ks if k <= str(dt.date.fromisoformat(ks[-1]) - dt.timedelta(days=365))]
    k18 = [k for k in ks if k >= "2018-06-01"]
    return {"od": ks[0][:7], "przed_chatgpt": round(cagr(k18[0], pre[-1]), 1) if k18 and pre and k18[0] < pre[-1] and cagr(k18[0], pre[-1]) is not None else None,
            "po_chatgpt": round(cagr(post0[0], ks[-1]), 1) if post0 else None,
            "razem_po_chatgpt_x": round(c[ks[-1]] / c[post0[0]], 2) if post0 else None,
            "spadek_max": round(100 * dd), "ostatni_rok": round(100 * (c[ks[-1]] / c[rok[-1]] - 1), 1) if rok else None,
            "pod_szczytem": round(100 * (c[ks[-1]] / szczyt - 1))}


def banka():
    out = {}
    for t, nm in {"CSCO": "Cisco", "INTC": "Intel", "QCOM": "Qualcomm", "ORCL": "Oracle", "MSFT": "Microsoft", "^IXIC": "Nasdaq"}.items():
        c = M.get(t, 946684800); ks = sorted(c)
        if not ks:
            continue
        szczyt = max((k for k in ks if k <= "2000-12-31"), key=lambda k: c[k])
        po = [k for k in ks if k > szczyt]; dno = min(po, key=lambda k: c[k]); powrot = next((k for k in po if c[k] >= c[szczyt]), None)
        out[nm] = {"szczyt": szczyt, "spadek": round(100 * (c[dno] / c[szczyt] - 1)), "powrot_do_szczytu": powrot[:4] if powrot else "nigdy (do dziś)",
                   "dzis_wobec_szczytu_2000": round(100 * (c[ks[-1]] / c[szczyt] - 1))}
    return out


def main():
    p1 = int(dt.datetime(2018, 1, 1).timestamp())
    syms = [t for g in SEG.values() for t in g]
    with cf.ThreadPoolExecutor(8) as ex:
        dane = dict(zip(syms, ex.map(lambda t: M.get(t, p1), syms)))
    wyn = {g: {t: dict(nazwa=nm, **(stats(dane.get(t) or {}) or {})) for t, nm in v.items()} for g, v in SEG.items()}
    b = banka()
    json.dump({"segmenty": wyn, "banka_2000": b, "chatgpt": CHATGPT}, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for g, v in wyn.items():
        po = [x["po_chatgpt"] for x in v.values() if x.get("po_chatgpt") is not None and "porównanie" not in x["nazwa"]]
        print("\n## %s  (mediana po ChatGPT: %s%%/rok)" % (g, round(st.median(po), 1) if po else "-"))
        for t, x in sorted(v.items(), key=lambda kv: -(kv[1].get("po_chatgpt") or -999)):
            print("  %-26s przed: %6s  po: %6s %%/rok (x%s)  maks. spadek %4s%%  rok %6s%%  pod szczytem %4s%%" % (
                x["nazwa"], x.get("przed_chatgpt"), x.get("po_chatgpt"), x.get("razem_po_chatgpt_x"), x.get("spadek_max"), x.get("ostatni_rok"), x.get("pod_szczytem")))
    print("\n## Bańka 2000:"); [print(" ", k, v) for k, v in b.items()]


if __name__ == "__main__":
    main()
