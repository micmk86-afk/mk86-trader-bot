"""Map 13F issuer names/CUSIPs to tickers (SEC company_tickers.json + known fund CUSIPs)."""
import json, re
SUF = set("INC INCORPORATED CORP CORPORATION CO COMPANY LTD LIMITED PLC NEW DEL CL A B C COM HLDGS HOLDINGS HOLDING GROUP GRP THE SA NV AG LP LLC ADR SPONSORED SPONS SHS ORD CLASS INTL TR TRUST N V S A".split())
CUSIP = {"464287200": "IVV", "46434G103": "IEMG", "922042858": "VWO", "78462F103": "SPY", "464287234": "EEM", "78463V107": "GLD",
         "46090E103": "QQQ", "464287465": "EFA", "922908769": "VTI", "464287655": "IWM", "46432F842": "IEFA", "464285105": "IAU",
         "92189F106": "VEA", "921943858": "VEA", "464287226": "AGG", "464287432": "TLT", "464287242": "LQD", "464286400": "EWZ"}
RECZNIE = {"ALPHABET": "GOOGL", "BERKSHIRE HATHAWAY": "BRK-B", "META PLATFORMS": "META", "FACEBOOK": "META", "BOOKING": "BKNG",
           "CANADIAN PAC": "CP", "CANADIAN PACIFIC KANSAS CITY": "CP", "WALGREENS BOOTS ALLIANCE": "WBA", "TAIWAN SEMICONDUCTOR MFG": "TSM",
           "ALIBABA GROUP HLDG": "BABA", "JD COM": "JD", "PINDUODUO": "PDD", "PDD HOLDINGS": "PDD", "BAIDU": "BIDU", "CHIPOTLE MEXICAN GRILL": "CMG",
           "RESTAURANT BRANDS INTL": "QSR", "HOWARD HUGHES": "HHH", "UNIVERSAL MUSIC GROUP": None, "LIBERTY SIRIUSXM": "LSXMA",
           "WASTE CONNECTIONS": "WCN", "CNH INDUSTRIAL": "CNH", "CHENIERE ENERGY": "LNG", "UBER TECHNOLOGIES": "UBER", "WASTE MGMT": "WM", "CANADIAN NATL RY": "CNI",
           "BANK AMER": "BAC", "LIBERTY BROADBAND": "LBRDK", "QORVO": "QRVO", "LAUDER ESTEE": "EL", "FIDELITY NATL INFORMATION": "FIS",
           "D R HORTON": "DHI", "AMERICAN INTL GROUP": "AIG", "LILLY ELI": "LLY", "MACYS": "M", "DISNEY WALT": "DIS", "UNITED TECHNOLOGIES": "RTX"}


def norm(s):
    w = re.sub(r"[^A-Z0-9 ]", " ", s.upper()).split()
    return " ".join(x for x in w if x not in SUF)


def mapa(path_ct):
    ct = json.load(open(path_ct)); by = {}
    for v in ct.values():
        by.setdefault(norm(v["title"]), v["ticker"].replace(".", "-"))
    return by


def ticker(cusip, nazwa, by):
    if cusip[:9] in CUSIP:
        return CUSIP[cusip[:9]]
    n = norm(nazwa)
    for k, t in RECZNIE.items():
        if n.startswith(norm(k)):
            return t
    if n in by:
        return by[n]
    w = n.split()
    for L in (3, 2):
        if len(w) >= L:
            pre = " ".join(w[:L]); c = [t for k, t in by.items() if k.startswith(pre)]
            if len(c) == 1:
                return c[0]
    if w:
        c = [t for k, t in by.items() if k == w[0] or k.startswith(w[0] + " ")]
        if len(c) == 1:
            return c[0]
    return None
