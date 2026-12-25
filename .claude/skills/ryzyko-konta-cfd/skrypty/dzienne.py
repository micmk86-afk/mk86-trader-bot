#!/usr/bin/env python3
"""Korekta na ruchy srodtygodniowe: bootstrap dziennych zwrotow z ostatniego roku (4 instrumenty).
Porownuje szanse wyczerpania bufora przy kontroli CO DZIEN i tylko CO TYDZIEN (5 sesji).
Uzycie: python3 dzienne.py daily_1y.csv [bufor_PLN]"""
import sys, json, numpy as np, pandas as pd
F = sys.argv[1] if len(sys.argv) > 1 else "daily_1y.csv"
BUF = float(sys.argv[2]) if len(sys.argv) > 2 else 1000.0
POS = {"gold": 5000.0, "silver": 3000.0, "btc": 1000.0, "gbpjpy": 5000.0}  # PRZYKLAD; prawdziwe w pozycje.json
df = pd.read_csv(F, index_col=0)
r_raw = df.pct_change().dropna()[list(POS)].values
import os
r = r_raw - r_raw.mean(axis=0) if os.environ.get("ZERO_DRIFT") else r_raw
expo = np.array(list(POS.values()))
rng = np.random.default_rng(5)
H, B, N = 20, 5, 30000
paths = np.empty((N, H, 4))
for i in range(N):
    seq = []
    while len(seq) < H:
        st = rng.integers(0, len(r) - B); seq.extend(r[st:st + B].tolist())
    paths[i] = np.cumprod(1 + np.array(seq[:H]), axis=0) - 1
P = (paths * expo).sum(axis=2)
daily = float((P.min(axis=1) <= -BUF).mean())
weekly = float((P[:, 4::5].min(axis=1) <= -BUF).mean())
end = float((P[:, -1] <= -BUF).mean())
out = {"dni_w_probce": len(r), "okres": [df.index[0], df.index[-1]], "bufor_PLN": BUF,
       "P_kontrola_codzienna_%": round(100 * daily, 1), "P_kontrola_tygodniowa_%": round(100 * weekly, 1),
       "P_tylko_na_koncu_4_tyg_%": round(100 * end, 1),
       "mnoznik_srodtygodniowy": round(daily / weekly, 2), "bez_trendu_(dryf=0)": bool(os.environ.get("ZERO_DRIFT"))}
print(json.dumps(out, ensure_ascii=False, indent=1))
