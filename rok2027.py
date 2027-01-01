"""Year 2027 live paper test: BUY (seasonal rule) vs SELL (the opposite, short) on all studied instruments.
Rule: rok2027/REGULA.md. Information, not investment advice. No real orders.
    python3 rok2027.py      one monthly step (idempotent per month), called from sezon_zywnosc.main
"""
import datetime as dt, json, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(HERE, "paper", "rok2027.json")
KOSZT, KWOTA, KONIEC = 0.006, 1000.0, dt.date(2027, 12, 31)
SKR = {"sty": 1, "lut": 2, "mar": 3, "kwi": 4, "maj": 5, "cze": 6, "lip": 7, "sie": 8, "wrz": 9, "paź": 10, "lis": 11, "gru": 12}


def plan():
    """{symbol: (name, Z, D)} frozen from the studies."""
    out = {}
    for f in ("zywnosc/wynik4.json", "mieso/wynik.json", "sezon_grupy/wynik.json", "sezon_grupy2/wynik.json", "sezon_grupy3/wynik.json"):
        p = os.path.join(HERE, f)
        if not os.path.exists(p):
            continue
        j = json.load(open(p))
        okna = j.get("okna") or j.get("instrumenty")
        for s, o in okna.items():
            if isinstance(o, dict) and "kup_po" in o and s not in out:
                out[s] = (o["nazwa"], SKR[o["kup_po"]], SKR[o["sprzedaj_po"]])
    out["SHW#lis"] = ("Sherwin-Williams – tylko listopad (jedyny istotny miesiąc)", 10, 11)
    return out


def klasy():
    """'dobry' / 'zły' / 'średni' per symbol from the 2024–2026 check (the user's request: watch good and bad in 2027)."""
    out = {"SHW#lis": "dobry"}
    for f in ("zywnosc/wynik4.json", "mieso/wynik.json", "sezon_grupy/wynik.json", "sezon_grupy2/wynik.json", "sezon_grupy3/wynik.json"):
        p = os.path.join(HERE, f)
        if not os.path.exists(p):
            continue
        j = json.load(open(p)); okna = j.get("okna") or {}
        for s, o in okna.items():
            v = [(r, q) for y, r, q in o.get("lata", []) if y >= 2024]
            if len(v) >= 2:
                sr, spy = st.fmean(r for r, _ in v), st.fmean(q for _, q in v)
                out.setdefault(s, "dobry" if sr > spy and sum(r > 0 for r, _ in v) >= 2 else "zły" if sr < 0 else "średni")
    return out


def nowy():
    return {"miesiac": None, "otwarte": {}, "zamkniete": []}


def _netto(kier, c0, c1):
    r = (1 - KOSZT) ** 2 * c1 / c0 - 1 if kier == "kup" else (1 - KOSZT) ** 2 * (2 - c1 / c0) - 1
    return KWOTA * r


def krok(stan, dzis, ceny, pl):
    """ceny: {symbol: price}, must include 'SPY'. Returns message lines."""
    klucz = "%04d-%02d" % (dzis.year, dzis.month)
    if stan["miesiac"] == klucz or dzis.year != 2027 and not (dzis.year == 2028 and dzis.month == 1):
        return []
    poprz = (dzis.month - 2) % 12 + 1            # the month that just ended
    L = []
    for k, p in list(stan["otwarte"].items()):
        s, kier = k.split("|")
        nm, Z, D = pl.get(s, (s, 0, 0))
        koniec = (kier == "kup" and poprz == D) or (kier == "sprzedaj" and poprz == Z) or dzis.year == 2028
        if koniec and s.split("#")[0] in ceny and "SPY" in ceny:
            n = _netto(kier, p["cena"], ceny[s.split("#")[0]]); spy = KWOTA * (ceny["SPY"] / p["spy"] - 1)
            stan["zamkniete"].append({"symbol": s, "nazwa": nm, "kierunek": kier, "od": p["od"], "do": str(dzis), "netto": round(n, 2), "spy": round(spy, 2)})
            del stan["otwarte"][k]
            L.append("%s %s: %+.0f zł (S&P %+.0f zł)" % ("Sprzedaż" if kier == "kup" else "Odkupienie", nm, n, spy))
    if dzis.year == 2027 and "SPY" in ceny:
        for s, (nm, Z, D) in pl.items():
            if s.split("#")[0] not in ceny:
                continue
            for kier, start in (("kup", Z), ("sprzedaj", D)):
                if poprz == start and "%s|%s" % (s, kier) not in stan["otwarte"]:
                    stan["otwarte"]["%s|%s" % (s, kier)] = {"cena": ceny[s.split("#")[0]], "spy": ceny["SPY"], "od": str(dzis)}
                    L.append("%s %s" % ("Kupno" if kier == "kup" else "Sprzedaż na krótko", nm))
    stan["miesiac"] = klucz
    return L


def podsumowanie(stan):
    out = {}
    for kier in ("kup", "sprzedaj"):
        x = [t for t in stan["zamkniete"] if t["kierunek"] == kier]
        if x:
            out[kier] = {"n": len(x), "srednio": st.fmean(t["netto"] for t in x), "na_plusie": 100 * sum(t["netto"] > 0 for t in x) / len(x),
                         "suma": sum(t["netto"] for t in x), "spy": st.fmean(t["spy"] for t in x)}
    return out


def tekst(stan):
    p = podsumowanie(stan)
    L = ["📅 <b>Rok 2027 na żywo: kupować czy sprzedawać?</b> (po 1000 zł na transakcję, na niby)"]
    for kier, nm in (("kup", "KUP (reguła sezonowa)"), ("sprzedaj", "SPRZEDAJ (na spadek)")):
        if kier in p:
            q = p[kier]
            L.append("%s: %d zamkniętych, średnio %+.0f zł, na plusie %.0f%%, razem %+.0f zł (S&P w tych oknach %+.0f zł)%s"
                     % (nm, q["n"], q["srednio"], q["na_plusie"], q["suma"], q["spy"], " – za mało danych" if q["n"] < 30 else ""))
        else:
            L.append("%s: jeszcze nic zamkniętego." % nm)
    kl = klasy()
    for k, opis in (("dobry", "Dobre w 2024–2026"), ("zły", "Złe w 2024–2026")):
        x = [t for t in stan["zamkniete"] if t["kierunek"] == "kup" and kl.get(t["symbol"]) == k]
        ile = sum(1 for v in kl.values() if v == k)
        if x:
            L.append("%s (%d instr.) w 2027, KUP: %d zamkniętych, średnio %+.0f zł, na plusie %.0f%% – %s" % (
                opis, ile, len(x), st.fmean(t["netto"] for t in x), 100 * sum(t["netto"] > 0 for t in x) / len(x),
                "nadal dobre" if st.fmean(t["netto"] for t in x) > st.fmean(t["spy"] for t in x) else "już nie lepsze od S&P"))
        else:
            L.append("%s (%d instr.): w 2027 jeszcze nic zamkniętego." % (opis, ile))
    L.append("Otwarte: %d (kup %d, na spadek %d)." % (len(stan["otwarte"]), sum(k.endswith("|kup") for k in stan["otwarte"]),
                                                     sum(k.endswith("|sprzedaj") for k in stan["otwarte"])))
    L.append("<i>Gra na spadek bez kosztu pożyczki – w praktyce droższa. Pełny wynik 1.01.2028.</i>")
    return "\n".join(L)


def wczytaj():
    return json.load(open(PLIK)) if os.path.exists(PLIK) else nowy()


def zapisz(stan):
    os.makedirs(os.path.dirname(PLIK), exist_ok=True)
    json.dump(stan, open(PLIK, "w"), ensure_ascii=False, indent=1)


def main(dzis=None):
    import sezon_zywnosc
    dzis = dzis or dt.datetime.now(dt.timezone.utc).date()
    pl = plan(); stan = wczytaj()
    ceny = {}
    for s in {x.split("#")[0] for x in pl} | {"SPY"}:
        try:
            ceny[s] = sezon_zywnosc.cena(s)
        except Exception as e:
            print("brak", s, type(e).__name__)
    L = krok(stan, dzis, ceny, pl)
    zapisz(stan)
    return L


if __name__ == "__main__":
    print("\n".join(main()) or "bez zmian")
    print(tekst(wczytaj()))
