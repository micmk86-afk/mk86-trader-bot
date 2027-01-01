"""Paper food-seasonality trader, monthly (zywnosc/, started 1.01.2027 at the user's request). Information, not advice.

The test did NOT confirm the pattern (zywnosc/WYNIKI.md: 49% in the vault, worse than holding in 4/4 ETFs), so this
runs only on paper, as a live check. Rule frozen from history 2006–2023: each food ETF is held (1000 zł) only in its
3 historically best months; cost 0.6% a side (foreign ETF at XTB). Benchmark: 1000 zł in each ETF held all the time.
Brake: after 24 months, if the seasonal book is behind holding, it turns itself off and says so.
    python3 sezon_zywnosc.py     one monthly step (idempotent per month)      /sezon in the bot: calendar + status
"""
import datetime as dt, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PLIK = os.path.join(HERE, "paper", "sezon_zywnosc.json")
WYNIK = os.path.join(HERE, "zywnosc", "wynik.json")
ETF = ["DBA", "WEAT", "CORN", "SOYB", "MOO"]
KOSZT, NA_ETF, HAMULEC_MIES = 0.006, 1000.0, 24
MIES = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik", "listopad", "grudzień"]


def tabela():
    """Food table merged with meat and animals (mieso/wynik.json) when present."""
    t = json.load(open(WYNIK))
    pm = os.path.join(HERE, "mieso", "wynik.json")
    if os.path.exists(pm):
        m = json.load(open(pm))
        for k, v in m["tabela"].items():
            if k not in t["tabela"]:
                t["tabela"][k] = v; t["instrumenty"][k] = m["instrumenty"][k]
    return t


def najlepsze(tab, sym, k=3):
    t = tab["tabela"][sym]
    return sorted((int(m) for m in t), key=lambda m: -t[str(m)]["sr_proc"])[:k]


def cena(sym):
    import ochrona
    r = ochrona.yahoo(sym, "1mo", "1d")
    c = [x for x in (r["indicators"]["quote"][0].get("close") or []) if x]
    return c[-1] if c else float(r["meta"]["regularMarketPrice"])


def nowy_stan(dzis):
    return {"start": str(dzis), "miesiac": None, "otwarte": {}, "zamkniete": [], "trzymanie": {}, "wylaczony": None}


def krok(stan, dzis, ceny, tab):
    """Close last month's positions, open this month's. Returns message lines."""
    klucz = "%04d-%02d" % (dzis.year, dzis.month)
    if stan["wylaczony"] or stan["miesiac"] == klucz:
        return []
    L = []
    for s, p in list(stan["otwarte"].items()):
        if s in ceny:
            netto = NA_ETF * (1 - KOSZT) ** 2 * ceny[s] / p["cena"] - NA_ETF
            stan["zamkniete"].append({"etf": s, "od": p["od"], "do": str(dzis), "netto": round(netto, 2)})
            del stan["otwarte"][s]
            L.append("Sprzedaż %s: %+.0f zł" % (s, netto))
    for s in ETF:
        if s in ceny and s not in stan["trzymanie"]:
            stan["trzymanie"][s] = {"cena": ceny[s], "od": str(dzis)}
        if s in ceny and dzis.month in najlepsze(tab, s):
            stan["otwarte"][s] = {"cena": ceny[s], "od": str(dzis)}
            L.append("Kupno %s na %s (historycznie jeden z 3 najlepszych miesięcy)" % (s, MIES[dzis.month - 1]))
    stan["miesiac"] = klucz
    s0 = dt.date.fromisoformat(stan["start"])
    if (dzis.year - s0.year) * 12 + dzis.month - s0.month >= HAMULEC_MIES:
        sez, trz = wyniki(stan, ceny)
        if sez < trz:
            stan["wylaczony"] = str(dzis)
            L.append("⛔ Hamulec: po %d miesiącach sezonowo %+.0f zł, trzymanie %+.0f zł – wyłączam." % (HAMULEC_MIES, sez, trz))
    return L


def wyniki(stan, ceny):
    sez = sum(t["netto"] for t in stan["zamkniete"])
    sez += sum(NA_ETF * (1 - KOSZT) ** 2 * ceny[s] / p["cena"] - NA_ETF for s, p in stan["otwarte"].items() if s in ceny)
    trz = sum(NA_ETF * (1 - KOSZT) ** 2 * ceny[s] / p["cena"] - NA_ETF for s, p in stan["trzymanie"].items() if s in ceny)
    return sez, trz


def kalendarz(tab, miesiac):
    rosnie, traci = [], []
    for s, t in tab["tabela"].items():
        x = t.get(str(miesiac))
        if not x:
            continue
        opis = "%s %+.1f%% (%d%% lat na plusie)" % (tab["instrumenty"][s], x["sr_proc"], x["na_plusie_proc"])
        if x["sr_proc"] >= 2:
            rosnie.append((x["sr_proc"], opis))
        elif x["sr_proc"] <= -2:
            traci.append((x["sr_proc"], opis))
    return sorted(rosnie, reverse=True), sorted(traci)


def kup_sprzedaj(miesiac):
    """Lines from test 4 (buy after the worst month, sell after the best), for the current month."""
    p = os.path.join(HERE, "zywnosc", "wynik4.json")
    if not os.path.exists(p):
        return []
    j = json.load(open(p))
    for folder in ("mieso", "sezon_grupy", "sezon_grupy2", "sezon_grupy3"):
        pm = os.path.join(HERE, folder, "wynik.json")
        if os.path.exists(pm):
            for k, o in json.load(open(pm))["okna"].items():
                if o.get("lata"):
                    j["instrumenty"].setdefault(k, o)
    skr = {"sty": 1, "lut": 2, "mar": 3, "kwi": 4, "maj": 5, "cze": 6, "lip": 7, "sie": 8, "wrz": 9, "paź": 10, "lis": 11, "gru": 12}
    kup = [o["nazwa"] for o in j["instrumenty"].values() if skr[o["kup_po"]] == (miesiac - 2) % 12 + 1]
    sprz = [o["nazwa"] for o in j["instrumenty"].values() if skr[o["sprzedaj_po"]] == (miesiac - 2) % 12 + 1]
    r = j["razem"].get("sejf", {})
    return ["Reguła „kup po najgorszym miesiącu, sprzedaj po najlepszym”: teraz kupno – %s; sprzedaż – %s. "
            "W 2024–2026: %s transakcji, średnio %+.1f%%, zyskownych %s%%."
            % (", ".join(kup) or "nic", ", ".join(sprz) or "nic", r.get("transakcji"), r.get("sredni_proc", 0), r.get("zyskownych_proc"))] + _mieso_linia()


def _mieso_linia():
    pm = os.path.join(HERE, "mieso", "wynik.json")
    if not os.path.exists(pm):
        return []
    r = json.load(open(pm))["razem"]; a, b = r.get("sejf", {}), r.get("spy_sejf", {})
    pg = os.path.join(HERE, "sezon_grupy", "wynik.json")
    ex = []
    if os.path.exists(pg):
        g = json.load(open(pg))["razem"]; c, d = g.get("sejf", {}), g.get("spy_sejf", {})
        ex = ["Owoce, napoje, leki, apteka, żywność, ubrania tą regułą w 2024–2026: %s transakcji, średnio %+.1f%%, zyskownych %s%% – "
              "S&P 500 w tych miesiącach %+.1f%%." % (c.get("transakcji"), c.get("sredni_proc", 0), c.get("zyskownych_proc"), d.get("sredni_proc", 0))]
    return ex + ["Mięso i zwierzęta tą regułą w 2024–2026: %s transakcji, średnio %+.1f%%, zyskownych %s%% – S&P 500 w tych samych "
            "miesiącach %+.1f%% (%s%%)." % (a.get("transakcji"), a.get("sredni_proc", 0), a.get("zyskownych_proc"), b.get("sredni_proc", 0), b.get("zyskownych_proc"))]


def tekst(dzis=None, ceny_fn=cena):
    dzis = dzis or dt.date.today()
    tab = tabela()
    r, t = kalendarz(tab, dzis.month)
    L = ["🌾 <b>Kalendarz żywności i mięsa: %s</b> (średnio 2006–2023)" % MIES[dzis.month - 1],
         "Zwykle rośnie: " + ("; ".join(o for _, o in r) or "nic wyraźnego"),
         "Zwykle traci: " + ("; ".join(o for _, o in t) or "nic wyraźnego"),
         ] + kup_sprzedaj(dzis.month) + [
         "⚠️ Test nie potwierdził tego wzorca: w 2024–2026 trafiał w 49% (rzut monetą), a handel sezonowy był gorszy od "
         "trzymania w 4 z 4 ETF-ów (zywnosc/WYNIKI.md). Dlatego tylko portfel na niby."]
    if os.path.exists(PLIK):
        stan = json.load(open(PLIK))
        ceny = {}
        for s in set(stan["otwarte"]) | set(stan["trzymanie"]):
            try:
                ceny[s] = ceny_fn(s)
            except Exception:
                pass
        sez, trz = wyniki(stan, ceny)
        L.append("Na niby od %s: sezonowo %+.0f zł (%d zamkniętych), trzymanie wszystkiego %+.0f zł. Teraz: %s"
                 % (stan["start"], sez, len(stan["zamkniete"]), trz, ", ".join(stan["otwarte"]) or "gotówka")
                 + (" – wyłączony %s" % stan["wylaczony"] if stan["wylaczony"] else ""))
    try:
        import rok2027
        L.append(rok2027.tekst(rok2027.wczytaj()))
    except Exception:
        pass
    L.append("<i>Informacja, nie porada inwestycyjna.</i>")
    return "\n".join(L)


def main():
    dzis = dt.datetime.now(dt.timezone.utc).date()
    stan = json.load(open(PLIK)) if os.path.exists(PLIK) else nowy_stan(dzis)
    ceny = {}
    for s in ETF:
        try:
            ceny[s] = cena(s)
        except Exception as e:
            print("brak", s, type(e).__name__)
    nowy_miesiac = stan["miesiac"] != "%04d-%02d" % (dzis.year, dzis.month)
    L = krok(stan, dzis, ceny, tabela())
    try:
        import rok2027
        L2 = rok2027.main(dzis)
    except Exception as e:
        L2 = []; print("rok2027:", type(e).__name__, e)
    if L2:
        L = L + ["", "📅 Rok 2027 (kupować czy sprzedawać):"] + L2[:25] + (["… i %d więcej" % (len(L2) - 25)] if len(L2) > 25 else [])
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    json.dump(stan, open(PLIK, "w"), ensure_ascii=False, indent=1)
    if stan["miesiac"] == "%04d-%02d" % (dzis.year, dzis.month) and (L or nowy_miesiac):
        import paper   # monthly card on the 1st: calendar + rule + paper status, even without trades
        paper.say_sygnal("🌾 <b>Żywność i mięso sezonowo (na niby)</b>\n" + ("\n".join(L) + "\n\n" if L else "") + tekst(dzis), html=True)
    print("\n".join(L) or "bez zmian")


if __name__ == "__main__":
    main()
