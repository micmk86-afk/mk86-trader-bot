#!/usr/bin/env python3
"""Ryzyko calego konta na 10 latach danych tygodniowych (zloto, srebro, BTC, GBPJPY).
Nie sklada zlecen, nie daje sygnalow. Uzycie: python3 konto10.py weekly.csv [bufor_PLN]
Pozycje (wartosc w PLN, wszystkie Buy) ustaw ponizej lub w pliku pozycje.json.
"""
import sys, json, os
import numpy as np, pandas as pd

F = sys.argv[1] if len(sys.argv) > 1 else "weekly.csv"
BUFFER = float(sys.argv[2]) if len(sys.argv) > 2 else 1000.0
POS = {"gold": 5000.0, "silver": 3000.0, "btc": 1000.0, "gbpjpy": 5000.0}  # PRZYKLAD; prawdziwe w pozycje.json (nigdy w repozytorium)
if os.path.exists("pozycje.json"):
    POS = json.load(open("pozycje.json"))
rng = np.random.default_rng(11)

df = pd.read_csv(F, parse_dates=["date"]).set_index("date")
ret = df.pct_change().dropna()
lr = np.log(df).diff().dropna()
out = {"dane": {"tygodni": len(df), "od": str(df.index[0].date()), "do": str(df.index[-1].date())}}

# --- korelacje i zmiennosc ---
out["zmiennosc_roczna_%"] = {c: round(float(lr[c].std() * np.sqrt(52) * 100), 1) for c in df.columns}
out["zmiennosc_ostatnie_52tyg_%"] = {c: round(float(lr[c].tail(52).std() * np.sqrt(52) * 100), 1) for c in df.columns}
out["korelacje_tygodniowe"] = lr.corr().round(2).to_dict()

# --- A. kalibracja: spadek >=10% w 4 tygodnie ---
def ncdf(x):
    from math import erf, sqrt
    return 0.5 * (1 + erf(x / sqrt(2)))

def calib(s, h=4, drop=0.10, vol_w=12, warm=104):
    px = s.values; r = np.log(s).diff().values; rows = []
    for t in range(warm, len(px) - h):
        sig = np.nanstd(r[t - vol_w + 1:t + 1], ddof=1)
        z = (np.log(1 - drop) + 0.5 * sig**2 * h) / (sig * np.sqrt(h))
        pm = ncdf(z)
        past = np.log(px[h:t + 1] / px[:t + 1 - h])
        ph = float((past <= np.log(1 - drop)).mean())
        y = float(px[t + h] / px[t] - 1 <= -drop)
        rows.append((pm, ph, y))
    a = np.array(rows); y = a[:, 2]
    b = lambda p: round(float(np.mean((p - y) ** 2)), 4)
    return {"n": len(a), "realna_czestosc": round(float(y.mean()), 3),
            "sr_prognoza_model": round(float(a[:, 0].mean()), 3),
            "sr_prognoza_historia": round(float(a[:, 1].mean()), 3),
            "brier_model": b(a[:, 0]), "brier_historia": b(a[:, 1]),
            "brier_staly_poziom_(od_poczatku)": b(np.full(len(y), float(y.mean())))}

out["kalibracja_4tyg_spadek10%"] = {c: calib(df[c]) for c in df.columns}

# --- B. walk-forward: filtr trendu SMA (pierwsza polowa -> wybor, druga -> ocena) ---
def sharpe(r):
    return float(r.mean() / r.std() * np.sqrt(52)) if r.std() > 0 else -9
def stat(r):
    eq = (1 + r).cumprod()
    return {"zwrot_%": round(100 * (eq.iloc[-1] - 1), 1), "max_obsuniecie_%": round(100 * (eq / eq.cummax() - 1).min(), 1)}
def trend_strat(s, n, cost=0.001):
    w = (s > s.rolling(n).mean()).astype(float).shift(1).fillna(0)
    r = s.pct_change().fillna(0)
    return w * r - w.diff().abs().fillna(0) * cost, w
wf = {}
for c in df.columns:
    s = df[c]; half = len(s) // 2
    best, bs = None, -99
    for n in (10, 20, 40):
        r, _ = trend_strat(s, n)
        sh = sharpe(r.iloc[:half])
        if sh > bs: best, bs = n, sh
    r, w = trend_strat(s, best)
    bh = s.pct_change().fillna(0)
    wf[c] = {"SMA_tyg_z_1_polowy": best, "filtr_trendu_2_polowa": stat(r.iloc[half:]),
             "kup_i_trzymaj_2_polowa": stat(bh.iloc[half:]), "sr_ekspozycja": round(float(w.iloc[half:].mean()), 2)}
out["walk_forward_trend_10lat"] = wf

# --- C. konto: historyczne okna 4-tygodniowe + bootstrap blokowy ---
cols = list(POS.keys())
expo = np.array([POS[c] for c in cols])
R = ret[cols].values  # tygodniowe proste zwroty

def paths_hist(Rm, h=4):
    return np.array([np.cumprod(1 + Rm[i:i + h], axis=0) - 1 for i in range(len(Rm) - h + 1)])  # n x h x k (przyblizenie sumy)

def pnl_from_cumret(cum):
    return (cum * expo).sum(axis=2)  # n x h

def breach(p, buf):
    return float((p.min(axis=1) <= -buf).mean())

res = {"pozycje_PLN": POS, "bufor_PLN": BUFFER, "horyzont": "4 tygodnie (kontrola na koncu kazdego tygodnia)"}
for name, Rm in (("10_lat", R), ("ostatnie_2_lata", R[-104:]), ("ostatni_rok", R[-52:])):
    P = pnl_from_cumret(paths_hist(Rm))
    res[name] = {
        "okien": len(P),
        "P(bufor wyczerpany)_%": round(100 * breach(P, BUFFER), 1),
        "strata_5pct_najgorszych_PLN": round(float(np.percentile(P[:, -1], 5)), 0),
        "najgorsze_okno_PLN": round(float(P[:, -1].min()), 0),
        "mediana_PLN": round(float(np.median(P[:, -1])), 0),
    }
# bootstrap blokowy (2-tyg. bloki) z calej historii
sims = 40000; h = 4; B = 2
paths = np.empty((sims, h, len(cols)))
for i in range(sims):
    seq = []
    while len(seq) < h:
        st = rng.integers(0, len(R) - B); seq.extend(R[st:st + B].tolist())
    paths[i] = np.cumprod(1 + np.array(seq[:h]), axis=0) - 1
Pb = pnl_from_cumret(paths)
res["bootstrap_10_lat"] = {"P(bufor wyczerpany)_%": round(100 * breach(Pb, BUFFER), 1),
                           "strata_5pct_najgorszych_PLN": round(float(np.percentile(Pb[:, -1], 5)), 0)}
# wrazliwosc: skala pozycji i bufor
sens = {}
for k in (1.0, 0.75, 0.5, 0.25):
    sens[f"pozycje_x{k}"] = {f"bufor_{int(b)}": round(100 * float((Pb * k).min(axis=1).__le__(-b).mean()), 1) for b in (BUFFER, BUFFER * 1.5, BUFFER * 2)}
res["wrazliwosc_P_%_skala_pozycji_i_bufor"] = sens
need = {}
for q in (0.10, 0.05):
    need[f"bufor_PLN_aby_P<={int(q*100)}%"] = round(float(-np.percentile(Pb.min(axis=1), q * 100)), 0)
res["potrzebny_bufor_PLN"] = need

# --- D. horyzonty 1/2/4 tyg. i najgorsze historyczne tygodnie dla dzisiejszych pozycji ---
hor = {}
for h in (1, 2, 4):
    Ph = pnl_from_cumret(paths_hist(R, h))
    hor[f"{h}_tyg"] = {"P(bufor wyczerpany)_%_10lat": round(100 * breach(Ph, BUFFER), 1),
                       "P_%_ostatnie_2_lata": round(100 * breach(pnl_from_cumret(paths_hist(R[-104:], h)), BUFFER), 1),
                       "strata_5pct_PLN": round(float(np.percentile(Ph[:, -1], 5)), 0)}
res["horyzonty"] = hor
w1 = (ret[cols].values * expo).sum(axis=1)
idx = np.argsort(w1)[:8]
res["najgorsze_tygodnie_dla_dzisiejszych_pozycji"] = [
    {"tydzien": str(ret.index[i].date()), "strata_PLN": round(float(w1[i]), 0),
     "wiecej_niz_bufor": bool(w1[i] <= -BUFFER)} for i in idx]
# przesuniecie bufora: ile PLN kosztuje spadek kazdego aktywa o 5% osobno
res["strata_PLN_przy_-5%_kazdego_aktywa"] = {c: round(-0.05 * POS[c], 0) for c in cols}
res["procent_spadku_calego_portfela_wyczerpujacy_bufor"] = round(100 * BUFFER / sum(POS.values()), 2)

# --- E. udzial w ryzyku (wkład w zmiennosc tygodniowa konta) ---
cov = np.cov(ret[cols].values.T)
wv = expo
pvar = float(wv @ cov @ wv)
contrib = (wv * (cov @ wv)) / pvar
res["zmiennosc_tygodniowa_konta_PLN"] = round(float(np.sqrt(pvar)), 0)
res["udzial_w_ryzyku_%"] = {c: round(100 * float(contrib[i]), 1) for i, c in enumerate(cols)}
res["udzial_w_ekspozycji_%"] = {c: round(100 * POS[c] / sum(POS.values()), 1) for c in cols}

# --- F. prog stop-out i model t-Studenta (grube ogony) ---
EQUITY = float(os.environ.get("EQUITY", 0) or 0)   # kapital wlasny (PLN), podaj w zmiennej EQUITY
MARGIN = float(os.environ.get("MARGIN", 0) or 0)   # depozyt (PLN), podaj w zmiennej MARGIN
if EQUITY > 0 and MARGIN > 0:
    stop = {}
    for th in (0.5, 0.3, 0.2):
        b = EQUITY - th * MARGIN
        stop[f"prog_{int(th*100)}%"] = {"bufor_PLN": round(b, 0),
            "P(wyczerpany)_4tyg_%": round(100 * breach(Pb, b), 1) if b > 0 else 100.0}
    res["poziom_depozytu_szac_%"] = round(100 * EQUITY / MARGIN, 0)
    res["wrazliwosc_na_prog_stopout"] = stop
# model t-Studenta: ta sama macierz kowariancji, df=4, tygodniowo
mu = ret[cols].mean().values; C = np.cov(ret[cols].values.T); L = np.linalg.cholesky(C)
def sim_t(df, n=40000, h=4):
    z = rng.standard_normal((n, h, len(cols))) @ L.T
    g = rng.chisquare(df, (n, h, 1)) / df
    x = mu + z / np.sqrt(g) * np.sqrt((df - 2) / df)
    return np.cumprod(1 + x, axis=1) - 1
tt = {}
for df in (3, 4, 6, 30):
    Pt = pnl_from_cumret(sim_t(df))
    tt[f"df={df}"] = {"P(bufor wyczerpany)_%": round(100 * breach(Pt, BUFFER), 1),
                      "strata_5pct_PLN": round(float(np.percentile(Pt[:, -1], 5)), 0)}
res["model_t_Studenta_4tyg"] = tt
# zmiennosc: cala dekada vs ostatni rok (skalowanie bootstrapu)
v_all = ret[cols].std().values; v_1y = ret[cols].tail(52).std().values
sc = v_1y / v_all
res["stosunek_zmiennosci_ostatni_rok_do_dekady"] = {c: round(float(sc[i]), 2) for i, c in enumerate(cols)}
Rs = R * sc  # bootstrap z zmiennoscia jak w ostatnim roku
paths2 = np.empty((20000, 4, len(cols)))
for i in range(20000):
    seq = []
    while len(seq) < 4:
        st = rng.integers(0, len(Rs) - 2); seq.extend(Rs[st:st + 2].tolist())
    paths2[i] = np.cumprod(1 + np.array(seq[:4]), axis=0) - 1
P2 = pnl_from_cumret(paths2)
res["bootstrap_przy_zmiennosci_z_ostatniego_roku"] = {"P(bufor wyczerpany)_%": round(100 * breach(P2, BUFFER), 1),
                                                       "strata_5pct_PLN": round(float(np.percentile(P2[:, -1], 5)), 0)}
out["konto_4tyg"] = res
print(json.dumps(out, ensure_ascii=False, indent=1))
