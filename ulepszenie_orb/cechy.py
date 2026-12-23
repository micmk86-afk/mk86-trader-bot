"""R10: przy jakich cechach dnia i spółki bot zarabia, a przy jakich traci (reguły zapisane 24.12.2026 przed liczeniem).

Cechy liczone z data-5m/ dla każdej transakcji z backtestu:
- luka otwarcia: otwarcie dnia względem zamknięcia poprzedniej sesji (%),
- RVOL: obrót pierwszych 15 minut względem mediany z 10 poprzednich sesji,
- szerokość zakresu: (szczyt − dołek pierwszych 15 minut) / cena (%),
- VIX z poprzedniego dnia.
Każda cecha dzielona na trzy równe grupy (tercyle). Porównanie średniego wyniku w R z przedziałem ufności z losowania
całych dni i poprawką Bonferroniego (12 porównań → przedział 99,6% zamiast 95%). Wynik to tylko kandydaci:
grupa „obiecująca” musi powtórzyć wynik na nowych sesjach (`--od=2026-12-24`, po 60 sesjach), zanim cokolwiek zmienimy.
Przy ≥ 100 transakcjach papierowych raport dokłada tło rynku zapisane przy wejściu (paper.py, pole „kontekst”).
"""
import datetime as dt, json, os, random, statistics, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest as bt, statystyki_spolek as ss
from filtry import daily_close, prev, CFG

POROWNAN = 12
ALPHA = 0.05 / POROWNAN


def day_ci(trades, boots=4000, seed=3, alpha=ALPHA):
    by = {}
    for d, r in trades:
        by.setdefault(d, []).append(r)
    days = list(by); rnd = random.Random(seed); ms = []
    for _ in range(boots):
        pick = [by[rnd.choice(days)] for _ in days]
        ms.append(sum(map(sum, pick)) / sum(map(len, pick)))
    ms.sort()
    return ms[int(alpha / 2 * boots)], ms[int((1 - alpha / 2) * boots) - 1]


def cechy(od=None):
    uni = ss.all_sessions()
    vix = daily_close("^VIX")
    rows = []
    for sym, sess in uni.items():
        days = sorted(sess)
        for i, d in enumerate(days):
            if od and d < od:
                continue
            bs = sess[d]
            t = bt.orb_day(bs, CFG)
            if not t or i < 10:
                continue
            prev_close = sess[days[i - 1]][-1][4]
            v15 = sum(b[5] for b in bs[:3])
            hist = [sum(b[5] for b in sess[x][:3]) for x in days[i - 10:i]]
            med = statistics.median(hist) if hist else 0
            hi, lo = max(b[2] for b in bs[:3]), min(b[3] for b in bs[:3])
            rows.append({"d": d, "R": t["R"], "luka": (bs[0][1] / prev_close - 1) * 100,
                         "rvol": v15 / med if med else None, "zakres": (hi - lo) / bs[0][1] * 100, "vix": prev(vix, d)})
    return rows


def raport(rows):
    out = []
    base = statistics.fmean(r["R"] for r in rows)
    for k, nazwa in (("luka", "luka otwarcia %"), ("rvol", "RVOL 15 min"), ("zakres", "szerokość zakresu %"), ("vix", "VIX")):
        xs = sorted(r[k] for r in rows if r[k] is not None)
        if len(xs) < 300:
            continue
        cut = [xs[len(xs) // 3], xs[2 * len(xs) // 3]]
        for g, (lo, hi) in enumerate(((-1e18, cut[0]), (cut[0], cut[1]), (cut[1], 1e18))):
            grp = [(r["d"], r["R"]) for r in rows if r[k] is not None and lo <= r[k] < hi]
            m = statistics.fmean(x for _, x in grp)
            a, b = day_ci(grp)
            out.append((nazwa, ["niska", "średnia", "wysoka"][g], "%.2f–%.2f" % (max(lo, xs[0]), min(hi, xs[-1])), len(grp), m, a, b,
                        "obiecująca (do potwierdzenia)" if a > 0 else "gorsza od zera" if b < 0 else "bez wniosku"))
    return base, out


if __name__ == "__main__":
    od = next((dt.date.fromisoformat(a[5:]) for a in sys.argv if a.startswith("--od=")), None)
    rows = cechy(od)
    base, out = raport(rows)
    print("transakcji: %d, średnio %+.3fR; przedziały %.1f%% (poprawka na %d porównań), losowanie całych dni" % (
        len(rows), base, 100 * (1 - ALPHA), POROWNAN))
    for r in out:
        print("%-22s %-8s %-14s n=%5d  %+.3fR  [%+.3f; %+.3f]  %s" % r)
