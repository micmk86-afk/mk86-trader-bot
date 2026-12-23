"""B2–B7: pomysły dla ORB sprawdzone na zapisanych sesjach (reguły zapisane 23.12.2026, przed liczeniem).

Baza: ORB 15 min, stop w połowie zakresu, cel 2R, koniec 15:55, koszt 0,02% za stronę, wszystkie spółki z data-5m/.
- B2 rynek: tylko dni, gdy SPY zamknął się poprzedniego dnia powyżej średniej z 20 sesji.
- B3 zmienność: tylko dni, gdy VIX zamknął się poprzedniego dnia poniżej 20.
- B4 spółki z historią: wybór spółek z trafnością ≥ 45% (min. 10 transakcji) w pierwszej połowie sesji,
  ocena tylko w drugiej połowie (żeby nie oceniać na tych samych danych, z których wybrano).
- B5 dni makro: pomijanie dni CPI, Fed i raportu z rynku pracy (makro.py zna tylko daty od 4.12.2026).
- B6 wyjście po 60 minutach od wejścia (o ile wcześniej nie ma stopu ani celu).
- B7 gra na spadek: lustrzane przebicie dołem zakresu (stop w połowie, cel 2R).
Wynik „wstępnie przechodzi”, gdy średni wynik > 0, dolna granica 95% CI > 0 i lepiej niż baza na tych samych dniach.
CI z losowania całych dni (spółki w jednym dniu ruszają się razem, więc losowanie pojedynczych transakcji zawyża pewność).
Nawet wtedy to tylko kandydat: prawdziwa ocena na nowych sesjach (jak POZNE_WEJSCIA.md):
`python3 ulepszenie_orb/filtry.py --od=2026-12-24`, gdy w data-5m będzie co najmniej 60 nowych sesji.
"""
import datetime as dt, json, os, statistics, sys, urllib.request
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import backtest as bt, makro, statystyki_spolek as ss

CFG = {"or_min": 15, "stop": "mid", "r": 2.0, "cost": 0.0002}


def daily_close(sym):
    r = urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=1y&interval=1d" % sym,
                               headers={"User-Agent": "Mozilla/5.0"})
    d = json.loads(urllib.request.urlopen(r, timeout=30).read())["chart"]["result"][0]
    return {dt.datetime.fromtimestamp(t, bt.NY).date(): c
            for t, c in zip(d["timestamp"], d["indicators"]["quote"][0]["close"]) if c}


def prev(series, day):
    ks = [k for k in series if k < day]
    return series[max(ks)] if ks else None


def time_exit(bs, cfg, minutes=60):
    """ORB long with an exit 60 minutes after the entry."""
    n = cfg["or_min"] // 5
    hi, lo = max(b[2] for b in bs[:n]), min(b[3] for b in bs[:n])
    for i in range(n, len(bs)):
        t_end = (bs[i][0] + dt.timedelta(minutes=5)).time()
        if not dt.time(9, 45) <= t_end <= dt.time(15, 30):
            continue
        if bs[i][4] > hi:
            entry = bs[i][4]; stop = int((hi + lo) / 2 * 100) / 100; risk = entry - stop
            if risk <= 0.01 or risk / entry < 0.001:
                return None
            target = entry + cfg["r"] * risk
            limit = bs[i][0] + dt.timedelta(minutes=5 + minutes)
            cut = [b for b in bs[i + 1:] if b[0] < limit]
            px, _ = bt.walk(cut + [b for b in bs[i + 1:] if b[0] >= limit][:1], 0, entry, stop, target, cfg["cost"])
            after = [b for b in bs[i + 1:] if b[0] >= limit]
            hit = any(b[3] <= stop or b[2] >= target for b in cut)
            if not hit and after:
                px = after[0][1]   # time is up: sell at the open of the next bar
            c = cfg["cost"]
            return {"date": bs[i][0].date().isoformat(), "R": (px * (1 - c) - entry * (1 + c)) / risk}
    return None


def short_day(bs, cfg):
    """Mirror image: a break below the range low, stop at the midpoint, target 2R below."""
    n = cfg["or_min"] // 5
    hi, lo = max(b[2] for b in bs[:n]), min(b[3] for b in bs[:n])
    for i in range(n, len(bs)):
        t_end = (bs[i][0] + dt.timedelta(minutes=5)).time()
        if not dt.time(9, 45) <= t_end <= dt.time(15, 30):
            continue
        if bs[i][4] < lo:
            entry = bs[i][4]; stop = round((hi + lo) / 2, 2); risk = stop - entry
            if risk <= 0.01 or risk / entry < 0.001:
                return None
            target = entry - cfg["r"] * risk
            px = bs[-1][4]
            for b in bs[i + 1:]:
                t, o, h, l, c_, _ = b
                if t.time() >= dt.time(15, 55): px = o; break
                if o >= stop: px = o; break
                if h >= stop: px = stop; break
                if o <= target: px = o; break
                if l <= target: px = target; break
            c = cfg["cost"]
            return {"date": bs[i][0].date().isoformat(), "R": (entry * (1 - c) - px * (1 + c)) / risk}
    return None


def day_ci(trades, boots=4000, seed=7):
    """95% CI of the mean R, resampling whole days."""
    import random
    by = {}
    for d, r in trades:
        by.setdefault(d, []).append(r)
    days = list(by)
    rnd = random.Random(seed)
    ms = []
    for _ in range(boots):
        pick = [by[rnd.choice(days)] for _ in days]
        n = sum(len(x) for x in pick)
        ms.append(sum(sum(x) for x in pick) / n)
    ms.sort()
    return ms[int(0.025 * boots)], ms[int(0.975 * boots)], len(days)


def summary(name, rs, base_rs):
    if not rs:
        return name, None
    s = bt.stats([r for _, r in rs])
    lo, hi, nd = day_ci(rs)
    s["ci95"] = (lo, hi)
    b = statistics.fmean(r for _, r in base_rs) if base_rs else 0
    ok = s["avg_R"] > 0 and s["ci95"][0] > 0 and s["avg_R"] > b
    return name, {"dni": nd, "n": s["n"], "avg_R": s["avg_R"], "ci95": s["ci95"], "baza_te_dni": b, "trafnosc": s["win_rate"],
                  "werdykt": "wstępnie przechodzi" if ok else "odpada"}


def main(od=None):
    uni = ss.all_sessions()
    if od:  # fresh check on sessions recorded after the rules were written (REGULA: from 2026-12-24, ≥ 60 days)
        uni = {k: {d: b for d, b in v.items() if d >= od} for k, v in uni.items()}
        uni = {k: v for k, v in uni.items() if v}
    days = sorted({d for s in uni.values() for d in s})
    spy, vix = daily_close("SPY"), daily_close("^VIX")
    sma = {}
    ks = sorted(spy)
    for i, k in enumerate(ks):
        if i >= 19:
            sma[k] = statistics.fmean(spy[x] for x in ks[i - 19:i + 1])
    base = [(sym, d, t) for sym, s in uni.items() for d, bs in s.items() for t in [bt.orb_day(bs, CFG)] if t]
    R = lambda xs: [(d, t["R"]) for _, d, t in xs]
    out = [summary("baza", R(base), R(base))]
    up = lambda d: prev(spy, d) is not None and prev(sma, d) is not None and prev(spy, d) > prev(sma, d)
    out[-1] = summary("B2 SPY > średnia 20", R([x for x in base if up(x[1])]), R(base))
    calm = lambda d: prev(vix, d) is not None and prev(vix, d) < 20
    out.append(summary("B3 VIX < 20", R([x for x in base if calm(x[1])]), R(base)))
    half = days[len(days) // 2]
    first = [x for x in base if x[1] < half]
    second = [x for x in base if x[1] >= half]
    by = {}
    for sym, d, t in first:
        by.setdefault(sym, []).append(t["R"] > 0)
    good = {s for s, w in by.items() if len(w) >= 10 and sum(w) / len(w) >= 0.45}
    out.append(summary("B4 dobre spółki (ocena w 2. połowie, %d spółek)" % len(good),
                       R([x for x in second if x[0] in good]), R(second)))
    macro = lambda d: not makro.events(d.isoformat())
    in_cal = [x for x in base if x[1] >= dt.date(2026, 12, 4)]
    out.append(summary("B5 bez dni makro (tylko od 4.12)", R([x for x in in_cal if macro(x[1])]), R(in_cal)))
    t60 = [t for s in uni.values() for bs in s.values() for t in [time_exit(bs, CFG)] if t]
    out.append(summary("B6 wyjście po 60 min", [(t["date"], t["R"]) for t in t60], R(base)))
    sh = [t for s in uni.values() for bs in s.values() for t in [short_day(bs, CFG)] if t]
    out.append(summary("B7 gra na spadek", [(t["date"], t["R"]) for t in sh], R(base)))
    print("Sesje: %s – %s (%d dni), spółek: %d" % (days[0], days[-1], len(days), len(uni)))
    for name, s in out:
        if s:
            print("%-48s dni=%2d n=%5d  średnio %+.3fR  CI [%+.3f, %+.3f]  baza %+.3fR  trafność %.0f%%  → %s" % (
                name, s["dni"], s["n"], s["avg_R"], s["ci95"][0], s["ci95"][1], s["baza_te_dni"], 100 * s["trafnosc"], s["werdykt"]))
    return out


if __name__ == "__main__":
    od = next((dt.date.fromisoformat(a[5:]) for a in sys.argv if a.startswith("--od=")), None)
    main(od)
