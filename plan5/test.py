"""5 plan improvement analyses (rule: plan5/REGULA.md). Measures only; the IKE split is not changed."""
import datetime as dt
import importlib.util
import json
import os
import random
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


s2 = _mod("s2", os.path.join(ROOT, "ike_historia", "symulacja2.py"))
p6 = _mod("p6", os.path.join(ROOT, "plan6", "test.py"))
W = {"VWCE": .25, "TBSP": .35, "XEON": .40}

# approximate yearly average NBP reference rate, % (from memory, rounded; see REGULA.md B2)
NBP = {2008: 5.8, 2009: 3.8, 2010: 3.5, 2011: 4.3, 2012: 4.6, 2013: 2.9, 2014: 2.4, 2015: 1.6, 2016: 1.5, 2017: 1.5, 2018: 1.5,
       2019: 1.5, 2020: 0.4, 2021: 0.4, 2022: 5.2, 2023: 6.5, 2024: 5.75, 2025: 5.2, 2026: 4.0}


# ---------- A: IKZE ----------
def a_ikze():
    out = {}
    for r in (0.044, 0.07):
        for lata in (5, 20, 30):
            fv = (1 + r) ** lata
            ike = 1000 * fv
            konto = 1000 + 1000 * (fv - 1) * 0.81
            w = {"IKE": round(ike), "zwykle_konto": round(konto)}
            for stawka in (0.12, 0.32):
                ikze = 1000 * fv * 0.90 + 1000 * stawka * (1 + r) ** (lata - 1)   # refund put into IKE a year later
                w["IKZE_%d" % round(100 * stawka)] = round(ikze)
            out["zwrot_%.1f_lat_%d" % (100 * r, lata)] = w
    out["limit_2027_zl"] = 12039.60
    out["zwrot_z_PIT_przy_pelnym_limicie_zl"] = {"12%": round(12039.60 * 0.12), "32%": round(12039.60 * 0.32)}
    out["uwaga"] = "IKZE: wypłata od 65 lat (IKE od 60); ryczałt 10% przy wypłacie; rozliczenie w Polsce niepotwierdzone"
    return out


# ---------- B: safe part in PLN ----------
def wiersze_b(rows):
    eur = s2.t.hist("EURPLN=X")
    days = [r["d"] for r in rows]
    E = s2.t.ffill(eur, [days[0] - dt.timedelta(days=1)] + days)
    prev = days[0] - dt.timedelta(days=1)
    b1, b2 = [], []
    for r in rows:
        fx = E[r["d"]] / E[prev] - 1 if E.get(prev) else 0.0
        xeon_eur = (1 + r["XEON"]) / (1 + fx) - 1
        pln = (NBP[r["d"].year] - 0.3) / 100 / 252
        b1.append(dict(r, XEON=xeon_eur)); b2.append(dict(r, XEON=pln))
        prev = r["d"]
    return b1, b2


def b_zlote(rows):
    b1, b2 = wiersze_b(rows)
    return {"XEON_z_kursem_obecnie": p6.opis_okien(rows)[0], "B1_gotowka_euro_bez_kursu": p6.opis_okien(b1)[0],
            "B2_gotowka_w_zl_przyblizona": p6.opis_okien(b2)[0]}


# ---------- C: contributions to the part that is short ----------
def okno_wplaty(rows, start):
    wart = {k: 0.0 for k in W}
    jedn, sz, dd = 1.0, 1.0, 0.0
    for d in range(p6.OKNO):
        r = rows[start + d]
        if d % p6.MIES == 0:
            suma = sum(wart.values()) + p6.WPLATA
            brak = {k: W[k] * suma - wart[k] for k in W}
            k = max(brak, key=brak.get)
            wart[k] += p6.WPLATA
        przed = sum(wart.values())
        for k in W:
            wart[k] *= 1 + r[k]
        po = sum(wart.values())
        if przed > 0:
            jedn *= po / przed; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
    return sum(wart.values()), dd


def c_wplaty(rows):
    starty = range(0, len(rows) - p6.OKNO, p6.MIES)
    w = [okno_wplaty(rows, s) for s in starty]
    k = [x[0] for x in w]
    return {"wplaty_do_brakujacej": {"mediana_zl": round(st.median(k)), "najgorszy_zl": round(min(k)),
                                     "okien_ze_spadkiem_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in w) / len(w), 1)},
            "wyrownywanie_co_miesiac": p6.opis_okien(rows, tryb="miesiac")[0], "wyrownywanie_co_rok": p6.opis_okien(rows, tryb="rok")[0]}


# ---------- D: currency conversion cost ----------
def d_waluty(rows):
    med = p6.opis_okien(rows)[0]["mediana_zl"]
    kupno = 30000 * 0.65 * 0.005
    sprzedaz = med * 0.65 * 0.005
    return {"koszt_przy_kupnie_zl": round(kupno), "koszt_przy_sprzedazy_na_koncu_zl": round(sprzedaz),
            "razem_zl": round(kupno + sprzedaz), "proc_wplat": round(100 * (kupno + sprzedaz) / 30000, 2),
            "uwaga": "rzadsze, większe wpłaty nie zmieniają kosztu w %; zmienia go tylko udział części w euro"}


# ---------- E: after 5 years (30 years) ----------
def e_sciezki(rows, sciezek=1000, lata=30, seed=5):
    random.seed(seed)
    blok, dni = 63, 252 * lata
    wyniki = {}
    for nazwa in ("stale_25_akcji", "stale_60_akcji", "malejaco_80_do_20"):
        konce, spadki = [], []
        for _ in range(sciezek):
            path = []
            while len(path) < dni:
                s = random.randrange(0, len(rows) - blok)
                path.extend(rows[s:s + blok])
            path = path[:dni]
            wart, jedn, sz, dd = 0.0, 1.0, 1.0, 0.0
            for d, r in enumerate(path):
                if d % 21 == 0:
                    akc = {"stale_25_akcji": .25, "stale_60_akcji": .60}.get(nazwa, .80 - .60 * d / dni)
                    reszta = 1 - akc
                    wart += 500
                    w = {"VWCE": akc, "TBSP": reszta * 35 / 75, "XEON": reszta * 40 / 75}
                ret = sum(w[k] * r[k] for k in w)
                wart *= 1 + ret; jedn *= 1 + ret; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
            konce.append(wart); spadki.append(dd)
        konce.sort(); spadki.sort()
        wyniki[nazwa] = {"wplaty_zl": 500 * 12 * lata, "mediana_zl": round(konce[sciezek // 2]), "zly_1_na_10_zl": round(konce[sciezek // 10]),
                         "dobry_1_na_10_zl": round(konce[sciezek * 9 // 10]), "najwiekszy_spadek_mediana_proc": round(100 * spadki[sciezek // 2], 1)}
    return wyniki


def main():
    rows = s2.dane()
    wyn = {"A_IKZE": a_ikze(), "B_czesc_bezpieczna_w_zl": b_zlote(rows), "C_wplaty_do_brakujacej": c_wplaty(rows),
           "D_przewalutowanie": d_waluty(rows), "E_po_5_latach_30_lat": e_sciezki(rows)}
    json.dump(wyn, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
