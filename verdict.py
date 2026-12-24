#!/usr/bin/env python3
"""Monthly verdict: is the paper record good enough to risk real savings? Sends it to Telegram.

The decision rule is fixed in advance (DECYZJA.md, 2026-12-20) and is not tuned to the results:

  TAK (mała kwota)  at least 250 closed ORB trades AND the average result after realistic costs is
                    above zero with the 95% confidence interval above zero AND the paper account beat
                    simply holding SPY over the same days
  NIE               the 95% interval of the average result after costs lies entirely below zero
  CZEKAJ            anything else (too few trades, or the result is indistinguishable from zero)

Costs: 2 bps a side on a USD account. PLN conversion is paid only on deposits and withdrawals, so it is
not charged per trade; the złoty amount is shown only as extra information.
"""
import datetime as dt
import json
import math
import os
import random
import statistics
import sys
import urllib.request

import notify

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "paper", "ledger.json")
MIN_TRADES = 250
ACCOUNT_USD = 5000.0   # paper account the $50-risk trades are measured against
BACKTEST_AVG_R = -0.059


def net_r(t, bps):
    c = bps / 10000
    risk = t["entry"] - t["stop"]
    return (t["exit"] * (1 - c) - t["entry"] * (1 + c)) / risk


def ci95(xs, groups=None, seed=19, boots=5000):
    """95% bootstrap interval of the mean. With groups (the session date) whole days are resampled:
    trades from one day move together with the market, so they are not independent, and treating them
    as independent makes the interval far too narrow (idea from the user's prawdopodobienstwo.py)."""
    clusters = {}
    for i, g in enumerate(groups if groups is not None else range(len(xs))):
        clusters.setdefault(g, []).append(xs[i])
    cl = list(clusters.values())
    rnd = random.Random(seed)
    means = []
    for _ in range(boots):
        pick = [x for c in rnd.choices(cl, k=len(cl)) for x in c]
        means.append(statistics.fmean(pick))
    means.sort()
    return means[int(0.025 * boots)], means[int(0.975 * boots)]


def spy_return(since):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/SPY?range=1y&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        res = json.loads(r.read())["chart"]["result"][0]
    pts = [(dt.datetime.utcfromtimestamp(ts).date(), c)
           for ts, c in zip(res["timestamp"], res["indicators"]["adjclose"][0]["adjclose"]) if c]
    # close of the trading day before the first paper trade, to the latest close
    before = [c for d, c in pts if d < since] or [pts[0][1]]
    return pts[-1][1] / before[-1] - 1


def pln_note(usd):
    """' (ok. X zł)' at the current USD/PLN rate, only as information; '' if the rate is unavailable."""
    try:
        req = urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/chart/PLN=X?range=1d&interval=1d",
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            rate = json.loads(r.read())["chart"]["result"][0]["meta"]["regularMarketPrice"]
        return " (ok. %+.0f zł)" % (usd * rate)
    except Exception:
        return ""


def decide(n, lo, hi, avg, beat_spy):
    if n >= 10 and hi < 0:  # NIE needs no minimum: rule of 20.12.2026 (prawdopodobienstwo.py checks the minimum first)
        return "NIE", "wynik po kosztach jest wyraźnie ujemny (cały przedział ufności poniżej zera)"
    if n >= MIN_TRADES and lo > 0 and beat_spy:
        return "TAK (mała kwota)", "dodatni wynik po kosztach, pewny statystycznie i lepszy od trzymania SPY"
    if n < MIN_TRADES:
        return "CZEKAJ", "za mało transakcji (%d z wymaganych %d)" % (n, MIN_TRADES)
    return "CZEKAJ", "wyniku nie da się odróżnić od zera albo nie pobił SPY"


def build(led, spy=None):
    cl = [t for t in led["orb"]["closed"] if t.get("exit") is not None]
    lines = ["WERDYKT MIESIĘCZNY, %s" % dt.date.today().isoformat()]
    if not cl:
        lines.append("Brak zamkniętych transakcji papierowych: nie ma jeszcze czego oceniać. CZEKAJ.")
        return "\n".join(lines), "CZEKAJ"
    start = min(dt.date.fromisoformat(t["date"]) for t in cl)
    days = len({t["date"] for t in cl})
    r2 = [net_r(t, 2) for t in cl]
    avg2 = statistics.fmean(r2)
    lo2, hi2 = ci95(r2, [t["date"] for t in cl]) if days > 1 else (float("-inf"), float("inf"))
    usd2 = sum(r * 50.0 for r in r2)
    acct_pct = usd2 / ACCOUNT_USD
    if spy is None:
        try:
            spy = spy_return(start)
        except Exception:
            spy = None
    beat = spy is not None and acct_pct > spy
    verdict, why = decide(len(cl), lo2, hi2, avg2, beat)
    wins = sum(r > 0 for r in r2)
    lines += [
        "Okres: od %s, %d sesji, %d transakcji ORB" % (start, days, len(cl)),
        "Trafione: %d (%.0f%%)" % (wins, 100 * wins / len(cl)),
        "Średnio na transakcję po kosztach:",
        "  konto w USD (0,02%%): %+.3fR, 95%% przedział (losowanie całych dni) [%+.3f, %+.3f]" % (avg2, lo2, hi2),
        "  backtest się spodziewał: %+.3fR" % BACKTEST_AVG_R,
        "Konto papierowe %.0f USD (ryzyko 50 USD na transakcję): %+.0f USD = %+.1f%%%s" % (
            ACCOUNT_USD, usd2, 100 * acct_pct, pln_note(usd2)),
        "Konto realnie (zakupy tylko za wolną gotówkę od 24.12.2026, po kosztach): %+.0f USD%s" % (
            sum(t["usd"] - (t["entry"] + t["exit"]) * 0.0002 * t["shares"] for t in cl),
            pln_note(sum(t["usd"] - (t["entry"] + t["exit"]) * 0.0002 * t["shares"] for t in cl))),
        "SPY w tym samym czasie: %s" % ("%+.1f%%" % (100 * spy) if spy is not None else "brak danych"),
    ]
    by_mood = {}
    for t, r in zip(cl, r2):
        by_mood.setdefault(t.get("mood", "brak danych"), []).append(r)
    if any(k in by_mood for k in ("pozytywny", "negatywny")):
        lines.append("Wg nastrojów w chwili wejścia (tylko obserwacja, nie wpływa na werdykt):")
        for k in ("pozytywny", "neutralny", "negatywny", "brak danych"):
            if k in by_mood:
                xs = by_mood[k]
                lines.append("  %s: %d transakcji, średnio %+.3fR" % (k, len(xs), statistics.fmean(xs)))
    hist = [h for h in led["rotation"]["history"] if "return" in h]
    if hist:
        eq = 1.0
        for h in hist:
            eq *= 1 + h["return"]
        lines.append("Rotacja ETF: %d mies., %+.1f%%" % (len(hist), 100 * (eq - 1)))
    try:  # yearly Belka estimate on the real (cash-limited) result, information only
        import paper
        lines.append(paper.belka_line(cl, dt.date.today().year))
    except Exception:
        pass
    after = [r for t, r in zip(cl, r2) if t.get("po_limicie")]
    if after:  # observation only: trades the daily loss limit would have skipped (DECYZJA.md 23.12.2026)
        before = [r for t, r in zip(cl, r2) if not t.get("po_limicie")]
        lines.append("Dzienny limit straty −3R (obserwacja): %d transakcji po limicie, średnio %+.3fR; pozostałe %+.3fR" % (
            len(after), statistics.fmean(after), statistics.fmean(before) if before else 0))
    try:  # pre-registered extra rule, judged only on sessions from 24.12.2026 (ulepszenie_orb/POZNE_WEJSCIA.md)
        sys.path.insert(0, os.path.join(HERE, "ulepszenie_orb"))
        import pozne_wejscia
        lines += pozne_wejscia.evaluate()
    except Exception as e:
        lines.append("Reguła „późne wejścia”: nie udało się policzyć (%s)" % type(e).__name__)
    lines += ["", "WERDYKT: %s" % verdict, "Dlaczego: %s" % why]
    if verdict.startswith("TAK"):
        lines.append("Jeśli już, to tylko kwota, której stratę zniesiesz, na koncie w USD, i dalej z limitem straty dziennej.")
    else:
        lines.append("Oszczędności: zamiast tego rozważ regularne kupowanie szerokiego ETF-u (np. na S&P 500 albo MSCI World), najlepiej w IKE/IKZE.")
    lines.append("Reguła ustalona z góry 20.12.2026 (DECYZJA.md). To nie jest porada inwestycyjna.")
    return "\n".join(lines), verdict


def main():
    if not os.path.exists(LEDGER):
        led = {"orb": {"closed": []}, "rotation": {"history": []}}
    else:
        with open(LEDGER) as f:
            led = json.load(f)
    text, verdict = build(led)
    text = "📊 " + text
    dni = len({t["date"] for t in led["orb"]["closed"] if t.get("exit") is not None})
    if verdict == "NIE" and dni >= 60:   # ORB end rule (DECYZJA.md 24.12.2026): no more single signals
        os.makedirs(os.path.join(HERE, "status"), exist_ok=True)
        json.dump({"wlaczone": True, "od": dt.date.today().isoformat(), "sesji": dni},
                  open(os.path.join(HERE, "status", "orb_cisza.json"), "w"))
        text += ("\n\n🛑 Reguła zakończenia: po %d sesjach wynik jest wyraźnie ujemny, więc bot przestaje wysyłać "
                 "pojedyncze sygnały KUP/SPRZEDAJ. Papier liczy dalej w tle, a asystent IKE działa bez zmian." % dni)
    try:   # 9: one message with the shadow variants too
        import importlib.util
        spec = importlib.util.spec_from_file_location("cien", os.path.join(HERE, "cien", "cien.py"))
        cien = importlib.util.module_from_spec(spec); spec.loader.exec_module(cien)
        text += "\n\n" + cien.raport(json.load(open(cien.PLIK)))
    except Exception as e:
        print("cień: %s" % e)
    try:
        print("[%s]\n%s" % (notify.send(text), text))
    except RuntimeError as e:
        print("[nie wysłano]\n%s\n%s" % (e, text))
        if os.environ.get("GITHUB_ACTIONS"):
            sys.exit(1)


if __name__ == "__main__":
    main()
