"""Czy bot na żywo robi to samo co backtest i nie widzi przyszłości (pomysł z „lookahead-analysis” Freqtrade).

Dla losowych sesji z data-5m/ puszcza paper.orb krok po kroku (co 5 minut widzi tylko świece, które już się
zamknęły) i porównuje wejście i wyjście z backtest.orb_day liczonym na całej sesji. Każda różnica to albo
zaglądanie w przyszłość, albo rozjazd kodu na żywo i backtestu, przez który statystyki nie pasowałyby do bota.
"""
import datetime as dt, json, os, random, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import backtest as bt, paper, statystyki_spolek as ss

N = int(os.environ.get("N_SESJI", "40"))


def main():
    daily = ss.daily_bars()
    pairs = [(s, d, bs) for s in paper.WATCHLIST for d, bs in bt.sessions(daily.get(s, [])).items()]
    random.Random(5).shuffle(pairs)
    paper.notify.send = lambda t, html=False, **k: "test"
    paper.sentiment.snapshot = lambda s: {"mood": "test"}
    paper.sentiment.line = lambda s: ""
    paper.makro.events = lambda d: []
    paper.full_name = lambda s: s
    paper.live_price = lambda s: None
    paper.kontekst_rynku = lambda: {}
    paper.nbp_usd = lambda d: None
    bad, checked, trades = [], 0, 0
    for sym, d, bs in pairs[:N]:
        paper.LEDGER = os.path.join(tempfile.mkdtemp(), "l.json")
        paper.WATCHLIST = [sym]
        bars5 = [(b[0], b[1], b[2], b[3], b[4]) for b in bs]
        now = dt.datetime.combine(d, dt.time(9, 45), bt.NY)
        end = dt.datetime.combine(d, dt.time(16, 10), bt.NY)
        while now <= end:
            paper.today_bars = lambda s, n: [b for b in bars5 if b[0] + dt.timedelta(minutes=5) <= n]
            paper.orb(now)
            now += dt.timedelta(minutes=5)
        led = json.load(open(paper.LEDGER))["orb"]
        live = led["closed"][0] if led["closed"] else None
        ref = bt.orb_day(bs, {"or_min": 15, "stop": "mid", "r": 2.0, "cost": 0})
        checked += 1
        if bool(live) != bool(ref):
            bad.append((sym, d, "na żywo" if live else "brak na żywo", "backtest" if ref else "brak w backteście",
                        live and round((live["entry"] - live["stop"]) / live["entry"] * 100, 3)))
            continue
        if live:
            trades += 1
            same = (abs(live["entry"] - ref["entry"]) < 1e-6 and live["stop"] == ref["stop"]
                    and abs(live["exit"] - ref["exit"]) <= 0.01)  # the bot rounds the target to the cent
            if not same:
                bad.append((sym, d, (live["entry"], live["stop"], live["exit"]), (ref["entry"], ref["stop"], ref["exit"])))
    print("sprawdzone sesje: %d, transakcje: %d, różnice: %d" % (checked, trades, len(bad)))
    for b in bad:
        print("  RÓŻNICA", b)
    assert not bad, "bot na żywo i backtest liczą inaczej"
    print("test_bez_przyszlosci: OK")


if __name__ == "__main__":
    main()
