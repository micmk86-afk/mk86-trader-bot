"""Ocena ryzyka konta CFD w jednym poleceniu (skill ryzyko-konta-cfd).

python3 ocena.py POZYCJE.json BUFOR_PLN [--equity E --margin M]
POZYCJE.json: {"gold": 5000, "silver": -3000, ...}  wartosc pozycji w PLN; minus = sprzedaz (Sell).
Instrumenty: gold, silver, btc, gbpjpy (kolumny w dane/weekly.csv i dane/daily_1y.csv).
Wynik: szansa wyczerpania bufora w 4 tygodnie (historia 10 lat, 2 lata, rok; kontrola tygodniowa i codzienna)
oraz w 13, 26 i 52 tygodnie (z trendem i bez),
bufor potrzebny na 5% i 1% ryzyka, rozmiar pozycji dla obecnego bufora, koszt nocy z tabel XTB, udzial w ryzyku.
Nie sklada zlecen. Pozycji nie zapisuje.
"""
import json, os, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DANE = os.path.join(os.path.dirname(HERE), "dane")
XTB = {"gold": "GOLD", "silver": "SILVER", "btc": "BITCOIN", "gbpjpy": "GBPJPY"}


def okna(lr, poz, h):
    """Worst P&L (PLN) seen at any checkpoint inside each h-step window, for signed positions."""
    w = np.array([poz[c] for c in lr.columns])
    x = lr.values
    out = []
    for i in range(len(x) - h + 1):
        cum = np.cumsum(x[i:i + h], axis=0)
        pnl = (np.exp(cum) - 1) @ w   # a Sell position (negative value) gains when the price falls
        out.append(pnl.min())
    return np.array(out)


def p_wyczerpania(minpnl, bufor):
    return float((minpnl <= -bufor).mean()) if len(minpnl) else float("nan")


def koszt_nocy(poz):
    p = os.path.join(HERE, "..", "..", "..", "..", "xtb", "koszty.json")
    try:
        st = json.load(open(p))["stawki"]
    except Exception:
        return None, {}
    tot, szcz = 0.0, {}
    for c, v in poz.items():
        r = st.get(XTB.get(c, ""))
        if r:
            d = abs(v) * (r["dlugie"] if v > 0 else r["krotkie"]) / 100
            szcz[c] = round(d * 365, 0); tot += d
    return round(tot, 2), szcz


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    poz = json.load(open(a[0])) if os.path.exists(a[0]) else json.loads(a[0])
    bufor = float(a[1])
    tyg = pd.read_csv(os.path.join(DANE, "weekly.csv"), parse_dates=["date"]).set_index("date")
    dz = pd.read_csv(os.path.join(DANE, "daily_1y.csv"), parse_dates=["date"]).set_index("date")
    cols = [c for c in poz if c in tyg.columns]
    brak = [c for c in poz if c not in tyg.columns]
    poz = {c: float(poz[c]) for c in cols}
    lrt, lrd = np.log(tyg[cols]).diff().dropna(), np.log(dz[cols].ffill()).diff().dropna()
    w10, w2, w1 = okna(lrt, poz, 4), okna(lrt.tail(104), poz, 4), okna(lrt.tail(52), poz, 4)
    d1 = okna(lrd, poz, 20)   # 4 weeks of sessions, checked every day
    mnoz = p_wyczerpania(d1, bufor) / max(p_wyczerpania(w1, bufor), 1e-9) if p_wyczerpania(w1, bufor) > 0 else None
    wynik = {
        "ekspozycja_PLN": round(sum(abs(v) for v in poz.values()), 0), "bufor_PLN": bufor,
        "bufor_jako_%_ekspozycji": round(100 * bufor / max(1, sum(abs(v) for v in poz.values())), 1),
        "P_wyczerpania_4tyg_%": {
            "10_lat_kontrola_tygodniowa": round(100 * p_wyczerpania(w10, bufor), 1),
            "2_lata_kontrola_tygodniowa": round(100 * p_wyczerpania(w2, bufor), 1),
            "rok_kontrola_tygodniowa": round(100 * p_wyczerpania(w1, bufor), 1),
            "rok_kontrola_codzienna": round(100 * p_wyczerpania(d1, bufor), 1)},
        "bufor_potrzebny_PLN": {   # daily checks of the last year, the strictest view
            "na_5%_ryzyka": round(float(-np.percentile(d1, 5)), 0),
            "na_1%_ryzyka": round(float(-np.percentile(d1, 1)), 0),
            "najgorsze_okno_10_lat_tyg": round(float(-w10.min()), 0)},
    }
    lc = lrt - lrt.mean()   # the same windows with the trend of the decade removed (no luck from a rising market)
    wynik["P_wyczerpania_dluzej_%"] = {"%d_tyg" % h: {"historia": round(100 * p_wyczerpania(okna(lrt, poz, h), bufor), 1),
                                                    "bez_trendu": round(100 * p_wyczerpania(okna(lc, poz, h), bufor), 1)}
                                       for h in (13, 26, 52)}
    q5 = -np.percentile(d1, 5)
    wynik["skala_pozycji_dla_5%_przy_obecnym_buforze"] = round(min(1.0, bufor / q5), 2) if q5 > 0 else 1.0
    cov = np.cov(lrt.tail(52).values.T) if len(cols) > 1 else np.array([[lrt.tail(52).values.var()]])
    wv = np.array([poz[c] for c in cols]); pv = float(wv @ cov @ wv)
    wynik["udzial_w_ryzyku_%"] = {c: round(100 * float(wv[i] * (cov @ wv)[i] / pv), 1) for i, c in enumerate(cols)} if pv > 0 else {}
    noc, szcz = koszt_nocy(poz)
    if noc is not None:
        wynik["koszt_nocy_XTB"] = {"koszt_zl_dziennie": round(-noc, 2),   # minus = XTB doplaca
                                   "zl_rocznie_wg_pozycji (minus = koszt)": szcz}
    if mnoz:
        wynik["mnoznik_kontroli_codziennej"] = round(mnoz, 2)
    if brak:
        wynik["pominiete_brak_danych"] = brak
    wynik["uwagi"] = ["Przeszlosc nie jest prognoza; grube ogony i luki cenowe moga dac wiecej strat.",
                      "Bufor = kapital wlasny minus prog stop-out (sprawdz poziom w XTB).", "To nie jest porada inwestycyjna."]
    print(json.dumps(wynik, ensure_ascii=False, indent=1))
    return wynik


if __name__ == "__main__":
    main()
