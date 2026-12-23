"""Ocena reguły z POZNE_WEJSCIA.md, tylko na sesjach od 24.12.2026. Zwraca linie tekstu do werdyktu."""
import datetime as dt, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import backtest as bt, statystyki_spolek as ss

START, MIN_SESSIONS = dt.date(2026, 12, 24), 60
WATCHLIST = ["AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "TSLA", "AMD", "NFLX", "AVGO",
             "JPM", "XOM", "COST", "LLY", "UNH", "BA", "DIS", "INTC", "PLTR", "COIN"]
CFG = {"or_min": 15, "stop": "mid", "r": 2.0, "cost": 0.0002}


def ci(tr, n=3000):
    by = {}
    for d, r in tr: by.setdefault(d, []).append(r)
    days = list(by.values()); rnd = random.Random(11); ms = []
    for _ in range(n):
        s = [x for _ in days for x in rnd.choice(days)]; ms.append(sum(s) / len(s))
    ms.sort(); return ms[int(.025 * n)], ms[int(.975 * n)]


def evaluate():
    daily = ss.daily_bars()
    alls, late = [], []
    days = set()
    for sym in WATCHLIST:
        for d, bs in bt.sessions(daily.get(sym, [])).items():
            if d < START:
                continue
            days.add(d)
            t = bt.orb_day(bs, CFG)
            if not t:
                continue
            alls.append((d, t["R"]))
            end = (dt.datetime.strptime(t["time"], "%H:%M") + dt.timedelta(minutes=5)).time()
            if end >= dt.time(10, 0):
                late.append((d, t["R"]))
    n = len(days)
    if not late:
        return ["Reguła „późne wejścia” (POZNE_WEJSCIA.md): brak jeszcze sesji od 24.12.2026."]
    m_all = sum(r for _, r in alls) / len(alls); m_late = sum(r for _, r in late) / len(late)
    lo, hi = ci(late)
    lines = ["Reguła „późne wejścia” (od 24.12.2026, %d sesji z %d wymaganych): %d transakcji, średnio %+.3fR "
             "[%+.3f; %+.3f]; wszystkie wejścia %+.3fR" % (n, MIN_SESSIONS, len(late), m_late, lo, hi, m_all)]
    if n >= MIN_SESSIONS:
        ok = m_late > 0 and lo > 0 and m_late > m_all
        lines.append("  ocena: %s" % ("ZALICZONA (może wejść jako papierowy sygnał)" if ok else "niezaliczona"))
    else:
        lines.append("  ocena dopiero przy %d sesjach; teraz to tylko podgląd" % MIN_SESSIONS)
    return lines


if __name__ == "__main__":
    print("\n".join(evaluate()))
