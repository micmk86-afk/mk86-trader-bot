"""Trend radar on ~150 XTB-like instruments (AI group reported separately). Rule: radar/REGULA.md. Paper only.
Information, not investment advice.
    python3 radar.py        one daily step (idempotent per day); Telegram only on new signals
    /radar in the bot       world overview + paper result
"""
import datetime as dt, json, os, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import koszty, moc

PLIK = os.path.join(HERE, "paper", "radar.json")
KWOTA, MIN_HAMULEC = 1000.0, 100
GRUPY = {
    "AI": "NVDA MSFT GOOGL META AMZN AVGO AMD TSM ASML ARM PLTR ORCL CRM SNOW SMCI MU ANET DELL CRWD NOW SMH SOXX BOTZ AIQ",
    "indeksy": "^GSPC ^NDX ^DJI ^RUT ^GDAXI ^FTSE ^FCHI ^STOXX50E ^N225 ^HSI FXI ETFBW20TR.WA ^IBEX FTSEMIB.MI ^SSMI ^AXJO",
    "sektory i kraje": "XLK XLF XLE XLV XLY XLP XLI XLB XLU XLRE XLC EWZ INDA EWJ EWG EWU EPOL MCHI EWY EWT",
    "surowce, waluty, krypto": "GC=F SI=F CL=F NG=F HG=F ZW=F ZC=F SB=F KC=F EURUSD=X USDPLN=X EURPLN=X GBPUSD=X USDJPY=X BTC-USD ETH-USD",
    "duże spółki": "AAPL TSLA BRK-B JPM V MA LLY UNH XOM WMT COST KO PG JNJ HD NFLX DIS BA CAT GE PKO.WA PKN.WA PZU.WA KGH.WA CDR.WA DNP.WA LPP.WA ALE.WA PEO.WA MBK.WA",
}
NAZWY = {"^GSPC": "US500", "^NDX": "US100", "^DJI": "US30", "^RUT": "US2000", "^GDAXI": "DE40", "^FTSE": "UK100", "^FCHI": "FRA40",
         "^STOXX50E": "EU50", "^N225": "JP225", "^HSI": "HK50", "FXI": "CHN50 (FXI)", "ETFBW20TR.WA": "W20 (ETF WIG20TR)", "^IBEX": "SPA35", "FTSEMIB.MI": "ITA40",
         "^SSMI": "SUI20", "^AXJO": "AUS200", "GC=F": "złoto", "SI=F": "srebro", "CL=F": "ropa", "NG=F": "gaz", "HG=F": "miedź",
         "ZW=F": "pszenica", "ZC=F": "kukurydza", "SB=F": "cukier", "KC=F": "kawa", "BTC-USD": "bitcoin", "ETH-USD": "ether"}
GRUPA = {s: g for g, v in GRUPY.items() for s in v.split()}


def nazwa(s):
    return NAZWY.get(s, s.replace(".WA", "").replace("=X", ""))


def koszt(s):
    if s.endswith(".WA") and GRUPA[s] != "indeksy":
        return koszty.SPREAD_AKCJE
    if GRUPA[s] in ("indeksy", "surowce, waluty, krypto"):
        return koszty.RUNDA_CFD_USD / 2
    return koszty.STRONA_AKCJE_USD


def seria(sym):
    import ochrona
    for rng in ("1y", "2y"):
        r = ochrona.yahoo(sym, rng, "1d")
        q = r["indicators"]["quote"][0].get("close") or []
        out = [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), c) for t, c in zip(r.get("timestamp", []), q) if c]
        if len(out) >= 60:
            return out[-260:]
    return out


def sygnal(ceny):
    """'kup' / 'sprzedaj' / None from the last two closes (SMA20 vs SMA50 cross)."""
    if len(ceny) < 51:
        return None
    def sma(n, k):
        return sum(ceny[len(ceny) - k - n:len(ceny) - k]) / n
    teraz, wczoraj = sma(20, 0) > sma(50, 0), sma(20, 1) > sma(50, 1)
    return "kup" if teraz and not wczoraj else "sprzedaj" if wczoraj and not teraz else None


def w_trendzie(ceny):
    return len(ceny) >= 50 and sum(ceny[-20:]) / 20 > sum(ceny[-50:]) / 50


def nowy():
    return {"dzien": None, "otwarte": {}, "zamkniete": [], "wylaczony": None, "przeglad": {}}


def krok(stan, dzis, serie):
    """serie: {symbol: [(date, close)]} up to the last closed session. Returns message lines."""
    if stan["dzien"] == str(dzis):
        return []
    L, spy = [], serie.get("^GSPC") or []
    spy_c = spy[-1][1] if spy else None
    for s, ser in serie.items():
        ceny = [c for _, c in ser]
        sg = sygnal(ceny)
        if not sg:
            continue
        c, k = ceny[-1], koszt(s)
        if sg == "sprzedaj" and s in stan["otwarte"]:
            p = stan["otwarte"].pop(s)
            n = KWOTA * ((1 - p["koszt"]) * (1 - k) * c / p["cena"] - 1)
            sp = KWOTA * (spy_c / p["spy"] - 1) if spy_c and p.get("spy") else None
            stan["zamkniete"].append({"symbol": s, "grupa": GRUPA[s], "od": p["od"], "do": str(dzis), "netto": round(n, 2),
                                      "spy": round(sp, 2) if sp is not None else None})
            L.append("🔻 Sprzedaż %s (%s): %+.0f zł%s" % (nazwa(s), GRUPA[s], n, "" if sp is None else " (S&P 500 w tym czasie %+.0f zł)" % sp))
        elif sg == "kup" and s not in stan["otwarte"] and not stan["wylaczony"]:
            stan["otwarte"][s] = {"cena": c, "koszt": k, "od": str(dzis), "spy": spy_c}
            L.append("🔺 Kupno %s (%s): średnia 20 dni przebiła 50 dni" % (nazwa(s), GRUPA[s]))
    # brake
    x = [t["netto"] for t in stan["zamkniete"]]
    if not stan["wylaczony"] and len(x) >= MIN_HAMULEC:
        kod, opis = moc.werdykt(len(x), st.fmean(x), st.stdev(x))
        if kod == "brak" and st.fmean(x) < 0:
            stan["wylaczony"] = str(dzis)
            L.append("⛔ Hamulec: po %d transakcjach średnio %+.1f zł – radar przestaje kupować. %s" % (len(x), st.fmean(x), opis))
    # overview
    tr = {s: w_trendzie([c for _, c in ser]) for s, ser in serie.items()}
    z20 = {s: ser[-1][1] / ser[-21][1] - 1 for s, ser in serie.items() if len(ser) > 21}
    top = sorted(z20, key=lambda s: -z20[s])
    stan["przeglad"] = {"dzien": str(dzis), "instrumentow": len(serie), "w_trendzie_proc": round(100 * sum(tr.values()) / max(1, len(tr))),
                        "ai_w_trendzie_proc": round(100 * sum(v for s, v in tr.items() if GRUPA[s] == "AI") / max(1, sum(GRUPA[s] == "AI" for s in tr))),
                        "najmocniejsze": [(nazwa(s), round(100 * z20[s], 1)) for s in top[:5]],
                        "najslabsze": [(nazwa(s), round(100 * z20[s], 1)) for s in top[-5:][::-1]]}
    stan["dzien"] = str(dzis)
    return L


def tekst(stan):
    p = stan.get("przeglad") or {}
    L = ["📡 <b>Radar rynków</b> (%s, %s instrumentów)" % (p.get("dzien", "–"), p.get("instrumentow", 0))]
    if p:
        L.append("W trendzie wzrostowym: %s%% wszystkich, AI: %s%%." % (p["w_trendzie_proc"], p["ai_w_trendzie_proc"]))
        L.append("Najmocniejsze 20 dni: " + ", ".join("%s %+.1f%%" % x for x in p["najmocniejsze"]))
        L.append("Najsłabsze 20 dni: " + ", ".join("%s %+.1f%%" % x for x in p["najslabsze"]))
    z = stan["zamkniete"]
    for nm, f in (("Wszystko", lambda t: True), ("AI", lambda t: t["grupa"] == "AI")):
        x = [t for t in z if f(t)]
        if x:
            sp = [t["spy"] for t in x if t["spy"] is not None]
            L.append("%s na niby: %d zamkniętych, średnio %+.0f zł, na plusie %.0f%%, razem %+.0f zł (S&P w tych okresach średnio %+.0f zł)%s"
                     % (nm, len(x), st.fmean(t["netto"] for t in x), 100 * sum(t["netto"] > 0 for t in x) / len(x), sum(t["netto"] for t in x),
                        st.fmean(sp) if sp else 0, " – za mało danych" if len(x) < 30 else ""))
        else:
            L.append("%s na niby: jeszcze nic zamkniętego." % nm)
    L.append("Otwarte: %d (AI: %d)%s." % (len(stan["otwarte"]), sum(GRUPA.get(s) == "AI" for s in stan["otwarte"]),
                                          " – kupowanie wyłączone %s" % stan["wylaczony"] if stan["wylaczony"] else ""))
    L.append("<i>Sygnał trendu nie jest prognozą; w testach historycznych ta reguła nie przeszła progu. Bez opłaty za noc w CFD. "
             "Informacja, nie porada inwestycyjna.</i>")
    return "\n".join(L)


def wczytaj():
    return json.load(open(PLIK)) if os.path.exists(PLIK) else nowy()


def main():
    dzis = dt.datetime.now(dt.timezone.utc).date()
    stan = wczytaj(); serie = {}
    for s in GRUPA:
        try:
            ser = [x for x in seria(s) if x[0] < dzis or s.endswith("-USD")]
            if len(ser) >= 51:
                serie[s] = ser
        except Exception as e:
            print("brak", s, type(e).__name__)
    L = krok(stan, dzis, serie)
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    json.dump(stan, open(PLIK, "w"), ensure_ascii=False, indent=1)
    if L:
        import paper
        paper.say_sygnal("📡 <b>Radar trendu (na niby)</b>\n" + "\n".join(L[:20]) + ("\n… i %d więcej" % (len(L) - 20) if len(L) > 20 else "")
                         + "\n\n" + tekst(stan), html=True)
    print("\n".join(L) or "bez zmian"); print(tekst(stan))


if __name__ == "__main__":
    main()
