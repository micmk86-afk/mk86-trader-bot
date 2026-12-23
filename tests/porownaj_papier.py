"""D3: czy prawdziwe transakcje papierowe zgadzają się z backtestem na zapisanych świecach (raz w tygodniu).

Różnice mogą mieć niewinne przyczyny (Yahoo poprawia świece po sesji, bot sprawdza co 2 minuty), ale duża liczba
różnic w wejściu albo w wyjściu oznacza błąd w liczeniu. Próg: ponad 20% różnych transakcji = błąd (kod wyjścia 1).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import backtest as bt, statystyki_spolek as ss

def main():
    led = json.load(open(os.path.join(ROOT, "paper", "ledger.json")))
    daily = ss.daily_bars()
    sess = {s: bt.sessions(b) for s, b in daily.items()}
    cfg = {"or_min": 15, "stop": "mid", "r": 2.0, "cost": 0}
    ok = bad = brak = 0
    rows = []
    for t in led["orb"]["closed"]:
        if t.get("exit") is None:
            continue
        import datetime as dt
        bs = sess.get(t["symbol"], {}).get(dt.date.fromisoformat(t["date"]))
        if not bs:
            brak += 1; continue
        ref = bt.orb_day(bs, cfg)
        same = ref and abs(ref["entry"] - t["entry"]) <= 0.02 and abs(ref["exit"] - t["exit"]) <= 0.02
        if same:
            ok += 1
        else:
            bad += 1
            rows.append((t["symbol"], t["date"], t["time"], round(t["entry"], 2), round(t["exit"], 2),
                         ref and (ref["time"], round(ref["entry"], 2), round(ref["exit"], 2))))
    n = ok + bad
    print("transakcje papierowe porównane: %d, zgodne %d, różne %d, bez zapisanych świec %d" % (n, ok, bad, brak))
    for r in rows:
        print("  RÓŻNE", r)
    return 0 if n == 0 or bad / n <= 0.2 else 1

if __name__ == "__main__":
    sys.exit(main())
