#!/usr/bin/env python3
"""Czy prognozy na koniec 2027 chronia przed stop-outem po drodze? Bootstrap 10-letnich zwrotow tygodniowych,
wycentrowany (dryf 0) i z dryfem rownym prognozie, horyzonty 13, 26 i 52 tygodnie. Bufor i pozycje stale.
Uzycie: python3 sciezka_roczna.py dane/weekly.csv [bufor_PLN] [pozycje.json albo JSON]"""
import sys, json, numpy as np, pandas as pd
F = sys.argv[1] if len(sys.argv) > 1 else "dane/weekly.csv"
BUF = float(sys.argv[2]) if len(sys.argv) > 2 else 1000.0
_p = sys.argv[3] if len(sys.argv) > 3 else "pozycje.json"
POS = json.load(open(_p)) if not _p.lstrip().startswith("{") else json.loads(_p); cols = list(POS); expo = np.array([POS[c] for c in cols])
df = pd.read_csv(F, parse_dates=["date"]).set_index("date")
R = df.pct_change().dropna()[cols].values
Rc = R - R.mean(axis=0)                      # wycentrowane
rng = np.random.default_rng(3)
# roczny zwrot z prognoz (nizszy koniec / mediana), PLN wg wartosci pozycji; GBPJPY 0
# scenariusze trendu: dryf 0 to podstawa; "prognozy" to cudze prognozy cen na 2027 (nie nasze, nie gwarancja)
scen = {"dryf 0": dict(gold=0, silver=0, btc=0, gbpjpy=0),
        "prognozy ostrozne": dict(gold=.13, silver=.15, btc=.34, gbpjpy=0),
        "prognozy mediany": dict(gold=.24, silver=.46, btc=.99, gbpjpy=0)}
def run(drift, H, N=20000, B=4):
    d = np.array([(1 + drift[c]) ** (1 / 52) - 1 for c in cols])
    hit = 0; end = []
    for _ in range(N):
        seq = []
        while len(seq) < H:
            s = rng.integers(0, len(Rc) - B); seq.extend((Rc[s:s + B] + d).tolist())
        path = np.cumprod(1 + np.array(seq[:H]), axis=0) - 1
        pnl = (path * expo).sum(axis=1)
        hit += pnl.min() <= -BUF; end.append(pnl[-1])
    return round(100 * hit / N, 1), round(float(np.median(end)), 0)
out = {"bufor_PLN": BUF, "pozycje": POS}
for nm, dr in scen.items():
    out[nm] = {f"{H}_tyg": dict(zip(["P(bufor wyczerpany)_%", "mediana_wyniku_PLN"], run(dr, H))) for H in (13, 26, 52)}
print(json.dumps(out, ensure_ascii=False, indent=1))
