"""Chart reading with honest base rates (lab add-on, 26.12.2026; rule: lab/REGULA.md, ulepszenie 3).
For each market: today's chart state (price vs SMA200, 12-month change, distance from the peak, 20-day volatility) and how often the market was
higher a year later in a similar state (same side of SMA200, same sign of the 12-month change) vs always. Forecasts are logged with a date and scored
after a year (hit rate and Brier score vs the base rate). Information, not investment advice."""
import datetime as dt, json, math, os, statistics as st, urllib.request

RYNKI = [("^GSPC", "S&P 500"), ("ACWI", "akcje świata"), ("^GDAXI", "DAX"), ("ETFBW20TR.WA", "WIG20 (ETF)"),
         ("GLD", "złoto"), ("BTC-USD", "bitcoin"), ("TLT", "obligacje USA 20+ lat"), ("PLN=X", "dolar w złotych")]


def pobierz(sym):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=631152000&period2=%d&interval=1d" % (
        sym.replace("^", "%5E"), int(dt.datetime.now().timestamp()) + 86400)
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    c = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
    return [(dt.datetime.utcfromtimestamp(t).date(), x) for t, x in zip(r["timestamp"], c) if x]


def stan(c, i, rok):
    sma = sum(c[i - 199:i + 1]) / 200
    v = st.pstdev([math.log(c[m] / c[m - 1]) for m in range(i - 20, i + 1)]) * math.sqrt(rok)
    return c[i] > sma, c[i] > c[i - rok], v


def odczyt(dane):
    """dane: {sym: [(date, price)]} -> list of dicts (one per market)."""
    out = []
    for sym, nazwa in RYNKI:
        if sym not in dane or len(dane[sym]) < 700:
            continue
        ks, c = [d for d, _ in dane[sym]], [x for _, x in dane[sym]]
        rok = 365 if sym.endswith("-USD") else 252
        i = len(c) - 1
        nad, plus, v = stan(c, i, rok)
        zakres = range(rok + 200, len(c) - rok)
        podobne = [j for j in zakres if stan(c, j, rok)[:2] == (nad, plus)]
        p_pod = sum(c[j + rok] > c[j] for j in podobne) / len(podobne) if podobne else None
        p_wsz = sum(c[j + rok] > c[j] for j in zakres) / len(zakres)
        out.append({"sym": sym, "nazwa": nazwa, "data": ks[-1].isoformat(), "cena": c[-1], "nad_sma200": nad, "zmiana_12m": c[i] / c[i - rok] - 1,
                    "od_szczytu": c[i] / max(c) - 1, "zmiennosc": v, "p_podobne": p_pod, "n_podobne": len(podobne), "p_zawsze": p_wsz})
    return out


def tekst(wyniki):
    f = lambda x: ("%+.0f%%" % (100 * x)).replace("-", "−")
    lin = ["📈 <b>Odczyt wykresów</b> (szansa, że za rok będzie wyżej):", ""]
    for w in wyniki:
        lin.append("• <b>%s</b>: %s średnią 200 dni, %s w rok, %s od szczytu → w podobnym stanie <b>%.0f%%</b> (zawsze %.0f%%)" % (
            w["nazwa"], "nad" if w["nad_sma200"] else "pod", f(w["zmiana_12m"]), f(w["od_szczytu"]), 100 * (w["p_podobne"] or 0), 100 * w["p_zawsze"]))
    lin += ["", "<i>Wykres zmienia szansę zwykle o 0–5 punktów: to nie jest prognoza „w górę / w dół”, tylko historia. Nie porada inwestycyjna.</i>"]
    return "\n".join(lin)


def ocena(log, dane):
    """Scores forecasts at least a year old: hit rate and Brier score of p_podobne vs p_zawsze."""
    wyn = []
    for p in log:
        ser = dane.get(p["sym"])
        if not ser:
            continue
        d0 = dt.date.fromisoformat(p["data"]); cel = d0 + dt.timedelta(days=365)
        po = [x for d, x in ser if d >= cel]
        if not po:
            continue
        y = 1.0 if po[0] > p["cena"] else 0.0
        wyn.append(((p["p_podobne"] - y) ** 2, (p["p_zawsze"] - y) ** 2, y))
    if not wyn:
        return None
    return {"ocenionych": len(wyn), "brier_wykres": round(st.fmean(a for a, _, _ in wyn), 4), "brier_baza": round(st.fmean(b for _, b, _ in wyn), 4),
            "wyzej_po_roku": round(st.fmean(y for _, _, y in wyn), 3)}


def dzienny(kat, teraz):
    plik = os.path.join(kat, "wykresy_prognozy.json")
    log = json.load(open(plik)) if os.path.exists(plik) else []
    dzis = teraz.date().isoformat()
    if any(p.get("zapisano") == dzis for p in log):
        return
    dane = {}
    for sym, _ in RYNKI:
        try:
            dane[sym] = pobierz(sym)
        except Exception:
            pass
    wyn = odczyt(dane)
    for w in wyn:
        log.append({k: (round(v, 6) if isinstance(v, float) else v) for k, v in w.items()} | {"zapisano": dzis})
    json.dump(log, open(plik, "w"), ensure_ascii=False, indent=0)
    oc = ocena(log, dane)
    md = tekst(wyn).replace("<b>", "**").replace("</b>", "**").replace("<i>", "*").replace("</i>", "*")
    md += "\n\nOcena prognoz sprzed roku: " + (json.dumps(oc, ensure_ascii=False) if oc else "jeszcze brak (pierwsze oceny od 26.12.2027).")
    open(os.path.join(kat, "WYKRESY.md"), "w").write("# Odczyt wykresów – stan na %s\n\n" % dzis + md + "\n")


if __name__ == "__main__":
    d = {s: pobierz(s) for s, _ in RYNKI}
    print(tekst(odczyt(d)).replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", ""))
