"""Warianty bota ORB w cieniu (pomysł 1; reguły: cien/REGULA.md, zapisane 24.12.2026).

Liczy V0–V6 na zapisanych świecach 5-minutowych (data-5m) od 28.12.2026, bez sygnałów na grupę. Wynik w
cien/wynik.json; ocena dopiero po 60 sesjach (raport() mówi wtedy „zaliczony / niezaliczony”).
python3 cien/cien.py [--druk]
"""
import datetime as dt, json, os, random, statistics as st, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "ulepszenie_orb"))
import backtest as bt
import paper
import rynki

OD = dt.date(2026, 12, 28)
SESJI_DO_OCENY = 60
CFG = {"or_min": 15, "stop": "mid", "r": 2.0, "cost": 0.0002}
PLIK = os.path.join(HERE, "cien", "wynik.json")
NAZWY = {"V0": "baza", "V1": "filtr rynku (S&P 500 nad średnią 20 dni)", "V2": "tylko wybicia 11:00–11:59",
         "V3": "tylko czwartki", "V4": "gra na spadek", "V5": "limit portfela (2 na branżę, stop −3R dziennie)",
         "V6": "tylko przy 🟢 środowisku", "V7": "połowa na 1R, reszta ze stopem na wejściu",
         "V8": "tylko przy wysokim obrocie (RVOL ≥ 2)", "V9": "AI odrzuca słabe sygnały (model z 24.12)"}


def model_ai():
    """V9: the AI filter trained on the sessions up to 22.12.2026 (ai_filtr/REGULA.md); None if unavailable."""
    try:
        import pickle
        return pickle.load(open(os.path.join(HERE, "ai_filtr", "model.pkl"), "rb"))
    except Exception as e:
        print("V9: brak modelu (%s)" % e)
        return None


def polowa(bs, t, cost=CFG["cost"]):
    """V7: the same entry; half closed at +1R, the other half's stop moves to the entry, target 2R, flat at 15:55."""
    i = next((k for k, b in enumerate(bs) if b[0].strftime("%H:%M") == t["time"]), None)
    if i is None:
        return None
    e, s0 = t["entry"], t["stop"]
    r = e - s0
    jeden, cel = e + r, t["target"]
    flat = dt.time(12, 55) if bs[0][0].date() in bt.harmonogram_czas.WCZESNIEJSZE_ZAMKNIECIE else dt.time(15, 55)
    pol, stop = None, s0
    for b in bs[i + 1:]:
        tt, o, h, l, c, _ = b
        if tt.time() >= flat:
            px = o; break
        if l <= stop:
            px = min(o, stop); break
        if pol is None and h >= jeden:
            pol, stop = jeden, e
        if h >= cel:
            px = cel; break
    else:
        px = bs[-1][4]
    reszta = (px * (1 - cost) - e * (1 + cost)) / r
    if pol is None:
        return reszta
    return 0.5 * (pol * (1 - cost) - e * (1 + cost)) / r + 0.5 * reszta


def rvol(sesje_sym, d, n=20):
    """Volume of the first 15 minutes against the median of the previous n sessions."""
    wol = lambda bs: sum(b[5] for b in bs[:3])
    prev = [wol(sesje_sym[x]) for x in sorted(k for k in sesje_sym if k < d)[-n:]]
    if len(prev) < 10:
        return None
    prev.sort()
    med = prev[len(prev) // 2]
    return wol(sesje_sym[d]) / med if med else None


def srodowisko_dni(spx, vix, sektory):
    """Environment light per day, from closes up to and including that day (used for the NEXT session)."""
    out = {}
    dni = sorted(spx)
    for i, d in enumerate(dni):
        c = [spx[x] for x in dni[:i + 1]]
        if len(c) < 200:
            continue
        sek = []
        for s in sektory.values():
            cs = [v for k, v in sorted(s.items()) if k <= d]
            if len(cs) >= 20:
                sek.append(rynki.nad_srednia(cs, 20))
        v = [x for k, x in sorted(vix.items()) if k <= d]
        k = {"spx_nad_50": rynki.nad_srednia(c, 50), "spx_nad_200": rynki.nad_srednia(c, 200),
             "szerokosc_20": sum(sek) / len(sek) if sek else None, "vix": v[-1] if v else None}
        out[d] = {"swiatlo": rynki.srodowisko(k), "nad20": rynki.nad_srednia(c, 20)}
    return out


def poprzedni(tlo, d):
    ks = [k for k in tlo if k < d]
    return tlo[max(ks)] if ks else None


def transakcje(sesje, tlo, branze):
    """{variant: [trade dicts]} over the sessions since OD; trade dict has date and R."""
    import filtry
    sys.path.insert(0, os.path.join(HERE, "ai_filtr"))
    out = {v: [] for v in NAZWY}
    ai = model_ai()
    vix = filtry.daily_close("^VIX") if ai else {}
    if ai:
        import importlib.util
        spec = importlib.util.spec_from_file_location("ai_test", os.path.join(HERE, "ai_filtr", "test.py"))
        ai_test = importlib.util.module_from_spec(spec); spec.loader.exec_module(ai_test)
    dni = sorted({d for s in sesje.values() for d in s if d >= OD})
    for d in dni:
        t_prev = poprzedni(tlo, d)
        dzien = []
        for sym in paper.WATCHLIST:
            bs = sesje.get(sym, {}).get(d)
            if not bs:
                continue
            t = bt.orb_day(bs, CFG)
            if t:
                t = dict(t, sym=sym, d=d)
                dzien.append(t)
                out["V0"].append(t)
                if t_prev and t_prev["nad20"]:
                    out["V1"].append(t)
                if (dt.datetime.strptime(t["time"], "%H:%M") + dt.timedelta(minutes=5)).hour == 11:
                    out["V2"].append(t)
                if d.weekday() == 3:
                    out["V3"].append(t)
                if t_prev and "🟢" in t_prev["swiatlo"]:
                    out["V6"].append(t)
                r7 = polowa(bs, t)
                if r7 is not None:
                    out["V7"].append(dict(t, R=r7))
                rv = rvol(sesje[sym], d)
                if rv is not None and rv >= 2:
                    out["V8"].append(t)
                if ai and str(d) > ai["do"]:
                    x = ai_test.cechy_transakcji(sesje[sym], d, t, filtry.prev(vix, d))
                    if x and ai["model"].predict_proba([x])[0][1] >= ai["prog"]:
                        out["V9"].append(t)
            s = filtry.short_day(bs, CFG)
            if s:
                out["V4"].append(dict(s, sym=sym, d=d))
        licz, suma = {}, 0.0   # V5: trades in order of entry; skip a third in one sector and any after −3R
        for t in sorted(dzien, key=lambda x: x["time"]):
            b = branze.get(t["sym"]) or t["sym"]
            if suma <= -3 or licz.get(b, 0) >= 2:
                continue
            licz[b] = licz.get(b, 0) + 1
            suma += t["R"]
            out["V5"].append(t)
    return out, dni


def przedzial(ts, poziom=0.99444, boots=4000, seed=11):
    """Mean R and its interval from resampling whole days (99.444% = 95% corrected for nine variants)."""
    if not ts:
        return None, None, None
    po_dniach = {}
    for t in ts:
        po_dniach.setdefault(t["date"], []).append(t["R"])
    dni = list(po_dniach.values())
    rnd = random.Random(seed)
    m = []
    for _ in range(boots):
        x = [r for dd in rnd.choices(dni, k=len(dni)) for r in dd]
        m.append(st.fmean(x))
    m.sort()
    a = (1 - poziom) / 2
    return st.fmean(t["R"] for t in ts), m[int(a * boots)], m[int((1 - a) * boots) - 1]


def policz(sesje=None, tlo=None, branze=None):
    import statystyki_spolek as ss
    sesje = sesje if sesje is not None else ss.all_sessions()
    if tlo is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("kat_dzienne", os.path.join(HERE, "katalizatory", "katalizatory.py"))
        kat = importlib.util.module_from_spec(spec); spec.loader.exec_module(kat)
        tlo = srodowisko_dni(kat.dzienne("^GSPC", 420), kat.dzienne("^VIX", 420),
                             {s: kat.dzienne(s, 60) for s in rynki.SEKTORY})
    if branze is None:
        branze = {s: v.get("branza") for s, v in (ss.load_odds() or {}).get("spolki", {}).items()}
    tr, dni = transakcje(sesje, tlo, branze)
    wynik = {"od": str(OD), "sesji": len(dni), "warianty": {}}
    for v, ts in tr.items():
        m, lo, hi = przedzial(ts)
        wynik["warianty"][v] = {"nazwa": NAZWY[v], "n": len(ts), "sredni_R": m, "od": lo, "do": hi}
    return wynik


def raport(w):
    L = ["🌗 <b>Warianty w cieniu</b> (od %s, %d z %d sesji do oceny)" % (
        dt.date.fromisoformat(w["od"]).strftime("%d.%m"), w["sesji"], SESJI_DO_OCENY)]
    baza = w["warianty"]["V0"]["sredni_R"]
    for v, x in w["warianty"].items():
        if not x["n"]:
            L.append("• %s %s: brak transakcji" % (v, x["nazwa"])); continue
        ocena = ""
        if w["sesji"] >= SESJI_DO_OCENY and v != "V0":
            ok = x["od"] > 0 and baza is not None and x["sredni_R"] > baza
            ocena = " → ✅ zaliczony" if ok else " → ❌ niezaliczony"
        L.append("• %s %s: %d transakcji, średnio %+.3fR%s" % (v, x["nazwa"], x["n"], x["sredni_R"], ocena))
    if w["sesji"] < SESJI_DO_OCENY:
        L.append("<i>Za wcześnie na wnioski: liczby z kilku sesji to głównie przypadek.</i>")
    try:   # 1.1 and 1.2: the same ORB on the XTB indices
        import importlib.util
        spec = importlib.util.spec_from_file_location("indeksy", os.path.join(HERE, "cien", "indeksy.py"))
        ind = importlib.util.module_from_spec(spec); spec.loader.exec_module(ind)
        if os.path.exists(ind.PLIK):
            L += ["", ind.raport(json.load(open(ind.PLIK)))]
    except Exception as e:
        print("indeksy: %s" % e)
    return "\n".join(L)


if __name__ == "__main__":
    w = policz()
    json.dump(w, open(PLIK, "w"), ensure_ascii=False, indent=1)
    if "--druk" in sys.argv:
        print(raport(w))
