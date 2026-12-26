#!/usr/bin/env python3
"""Paper-trading signals sent to Telegram (WhatsApp as a fallback). No real orders, ever.

  python3 paper.py orb        intraday: opening-range breakout on the watchlist; run every few minutes
                              during the US session. Opens a paper position on a trigger (KUPNO) and
                              closes it on the stop, the target or at 15:55 New York time (SPRZEDAŻ)
  python3 paper.py rotation   after the close: monthly top-3 ETF momentum; says what to hold when it changes
  python3 paper.py demo       one example KUP and SPRZEDAJ message, to check the format
  python3 paper.py summary    the paper ledger so far: trades, win rate, result in R and in dollars
  python3 paper.py statystyki per-company backtest statistics, the paper result and the 10% / 15% stop variants

Every message is marked PAPIER. The ledger lives in paper/ledger.json, so the results can be checked
later against the backtest. Without Telegram/WhatsApp settings the messages are only printed.

Both strategies FAILED to show a reliable edge in the backtests (see WYNIKI.md). This is a way to watch
them live without money, not a recommendation.
"""
import datetime as dt
import json
import math
import os
import sys
import urllib.request
from zoneinfo import ZoneInfo

import harmonogram_czas
import makro
import notify
import sentiment
import statystyki_spolek

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "paper", "ledger.json")
NY = ZoneInfo("America/New_York")
WATCHLIST = ["AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "TSLA", "AMD", "NFLX", "AVGO",
             "JPM", "XOM", "COST", "LLY", "UNH", "BA", "DIS", "INTC", "PLTR", "COIN"]
RISK_ETFS = ["SPY", "QQQ", "IWM", "DIA", "MDY", "EFA", "EEM", "VGK", "EWJ", "HYG", "GLD", "SLV",
             "DBC", "USO", "VNQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
RISK_USD = 50.0        # paper risk per ORB trade
ACCOUNT_USD = 5000.0   # paper account: shares are bought only with the cash not already in open positions
DAY_LOSS_LIMIT_R = -3.0  # observation only (DECYZJA.md 23.12.2026): a real account would stop for the day here
OR_MIN, TARGET_R = 15, 2.0
BACKTEST_WIN, BACKTEST_N = 0.407, 7436   # WYNIKI.md: share of winning ORB trades in the backtest
COST_SIDE = 0.0002   # cost per side on a USD account (spread); PLN conversion happens only on deposits/withdrawals
_PLN = []


def usdpln():
    """Current USD/PLN rate from Yahoo (only to show amounts in złoty as extra information); None if unavailable."""
    if not _PLN:
        try:
            _PLN.append(chart("PLN=X", "1d", "1d")["meta"]["regularMarketPrice"])
        except Exception:
            _PLN.append(None)
    return _PLN[0]


_NBP = {}
_EUR = []
XTB_LIMIT_EUR = 100000.0   # XTB: 0% commission on stocks/ETFs up to this monthly turnover, then 0.2% (min 10 EUR)


def nbp_usd(day):
    """Official NBP average USD rate (table A) from the last business day before `day`, the rate PIT-38 uses.
    None when the NBP API cannot be reached (then the Yahoo rate stands in)."""
    day = dt.date.fromisoformat(str(day)[:10])
    if day not in _NBP:
        try:
            a, b = day - dt.timedelta(days=10), day - dt.timedelta(days=1)
            url = "https://api.nbp.pl/api/exchangerates/rates/a/usd/%s/%s/?format=json" % (a, b)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=15) as r:
                _NBP[day] = json.loads(r.read())["rates"][-1]["mid"]
        except Exception:
            _NBP[day] = None
    return _NBP[day]


def eurusd():
    if not _EUR:
        try:
            _EUR.append(chart("EURUSD=X", "1d", "1d")["meta"]["regularMarketPrice"])
        except Exception:
            _EUR.append(1.17)
    return _EUR[0]


def xtb_prowizje(closed):
    """Extra XTB commission per closed trade (USD, both sides), in time order within each month: once the month's
    turnover passes 100 000 EUR, every further side pays 0.2% (min 10 EUR). Returns {id(trade): usd}."""
    rate = eurusd()
    out, cum = {}, {}
    for t in sorted(closed, key=lambda t: (t["date"], t.get("time", ""))):
        m = t["date"][:7]
        fee = 0.0
        for px in (t["entry"], t["exit"]):
            eur = px * t["shares"] / rate
            before = cum.get(m, 0.0)
            cum[m] = before + eur
            over = cum[m] - max(before, XTB_LIMIT_EUR)
            if over > 0:
                fee += max(10.0, 0.002 * over) * rate
        out[id(t)] = fee
    return out, cum


BELKA = 0.19  # Polish capital-gains tax on the year's net result (PIT-38); losses offset gains of the same year


def _zl_txt(x):
    return "{:,.0f} zł".format(x).replace(",", " ").replace("-", "−")


def belka(closed, year):
    """Year-to-date result of closed trades in złoty after costs, the estimated tax and what is left.
    Costs include the XTB commission above the monthly limit. Each trade uses the NBP rate of the business day
    before it closed (stored at the close; the Yahoo rate when NBP was unreachable)."""
    rate_now = usdpln() or 0
    fees, _ = xtb_prowizje([t for t in closed if t.get("exit") is not None])
    net = 0.0
    for t in closed:
        if t.get("exit") is None or not str(t.get("date", "")).startswith(str(year)):
            continue
        usd = t["usd"] - (t["entry"] + t["exit"]) * COST_SIDE * t["shares"] - fees.get(id(t), 0)
        net += usd * (t.get("usdpln_nbp") or t.get("usdpln") or rate_now)
    tax = max(0.0, net) * BELKA
    return net, tax, net - tax


def belka_line(closed, year):
    """One line for messages, e.g. 'Rok 2026: wynik +1 200 zł, podatek Belki ok. 228 zł, zostaje 972 zł'."""
    net, tax, left = belka(closed, year)
    if not any(str(t.get("date", "")).startswith(str(year)) and t.get("exit") is not None for t in closed):
        return "🧾 Rok %s: brak zamkniętych transakcji, podatek Belki 0 zł" % year
    if net >= 0:
        return "🧾 Rok %s: wynik %s, podatek Belki ok. %s, zostaje %s" % (
            year, "+" + _zl_txt(net), _zl_txt(tax), _zl_txt(left))
    return "🧾 Rok %s: wynik %s, podatek Belki 0 zł (strata zmniejszy podatek od zysków w tym roku lub kolejnych 5 latach)" % (
        year, _zl_txt(net))


def zl(usd):
    """' (ok. 123 zł)' or '' when the rate is unavailable."""
    r = usdpln()
    return (" (ok. {:+,.0f} zł)".format(usd * r)).replace(",", " ").replace("-", "−") if r else ""


def odds(sym):
    """Win share for this company (paper/odds.json), its sector when it has too few trades, else all."""
    try:
        return statystyki_spolek.odds_for(sym) or (BACKTEST_WIN, BACKTEST_N)
    except Exception:
        return BACKTEST_WIN, BACKTEST_N
WARSAW_TZ = ZoneInfo("Europe/Warsaw")
_NAMES = {}


def full_name(sym):
    """Company name from Yahoo (e.g. Exxon Mobil Corporation); the ticker if it cannot be read."""
    if sym not in _NAMES:
        try:
            m = chart(sym, "1d", "1d").get("meta", {})
            _NAMES[sym] = m.get("longName") or m.get("shortName") or sym
        except Exception:
            _NAMES[sym] = sym
    return _NAMES[sym]
ROTATION_USD = 10000.0  # paper money in the rotation


def chart(sym, rng, interval):
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=%s&interval=%s&includePrePost=false"
           % (sym.replace(".", "-"), rng, interval))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())["chart"]["result"][0]


def load_ledger():
    if os.path.exists(LEDGER):
        with open(LEDGER) as f:
            return json.load(f)
    return {"orb": {"open": {}, "closed": [], "done": {}}, "rotation": {"holdings": [], "month": None, "history": []}}


def save_ledger(led):
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(led, f, indent=1)


FAILED = []  # messages that no channel delivered
SENT = []    # channels that delivered


CISZA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "status", "cisza.json")
ORB_CISZA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "status", "orb_cisza.json")


def wyciszone():
    """Why single KUP/SPRZEDAJ messages are not sent (the day summary still lists every trade), or None.
    /cisza turns quiet mode on and off; the ORB end rule (DECYZJA.md 24.12.2026) silences after a NIE verdict."""
    for plik, powod in ((ORB_CISZA, "bot ORB zakończony regułą z 24.12.2026"), (CISZA, "tryb cichy (/cisza)")):
        try:
            if json.load(open(plik)).get("wlaczone"):
                return powod
        except Exception:
            pass
    return urlop() or ("tryb spokojny (/spokojnie)" if spokojnie() else None)


URLOP = os.path.join(HERE, "status", "urlop.json")
SPOKOJNIE = os.path.join(HERE, "status", "spokojnie.json")


def spokojnie():
    """Calm mode, ON by default: no single paper signals, the day summary only on Fridays, no market panel, dividend
    or knowledge messages, the morning brief only on Mondays. IKE, alarms, verdicts and XTB cost changes still come.
    /spokojnie switches it."""
    try:
        return bool(json.load(open(SPOKOJNIE)).get("wlaczone", True))
    except Exception:
        return True


def urlop(dzis=None):
    """7.6: /urlop 14 – until that day only what matters (IKE, alarms); signals and the morning brief wait."""
    dzis = dzis or dt.date.today()
    try:
        do = json.load(open(URLOP)).get("do")
        if do and dzis.isoformat() <= do:
            return "urlop do %s (/urlop 0 kończy)" % dt.date.fromisoformat(do).strftime("%d.%m")
    except Exception:
        pass
    return None


def say_sygnal(text, html=False):
    """Buy/sell messages: sent unless silenced; the paper ledger records the trade either way."""
    w = wyciszone()
    if w:
        print("[wyciszone: %s]\n%s\n" % (w, text))
    else:
        say(text, html=html)


def say(text, html=False):
    text = "📄 PAPIER (bez prawdziwych pieniędzy)\n" + ("\n" if html else "") + text
    try:
        ch = notify.send(text, html=html)
        SENT.append(ch)
        print("[%s]\n%s\n" % (ch, text))
    except RuntimeError as e:
        FAILED.append(str(e))
        print("[nie wysłano]\n%s\n%s\n" % (e, text))


# ------------------------------------------------------------------------------ ORB
def kontekst_rynku():
    """Market background for the trade log (rynki.kontekst, cached for the day); {} when unavailable."""
    try:
        import rynki
        return {k: v for k, v in rynki.kontekst().items() if k != "dzien"}
    except Exception:
        return {}


def branza(sym):
    try:
        return (statystyki_spolek.load_odds() or {}).get("spolki", {}).get(sym, {}).get("branza")
    except Exception:
        return None


def live_price(sym):
    """Last traded price (Yahoo, up to ~1 minute old) or None."""
    try:
        return chart(sym, "1d", "1m")["meta"]["regularMarketPrice"]
    except Exception:
        return None


def poslizg(closed):
    """Average move from the breakout bar's close (the price in the statistics) to the price when the signal was
    sent, in %. Positive = buying later costs more. Returns (mean %, n)."""
    xs = [(t["cena_sygnal"] / t["entry"] - 1) * 100 for t in closed if t.get("cena_sygnal") and t.get("entry")]
    return (sum(xs) / len(xs), len(xs)) if xs else (None, 0)


def today_bars(sym, now):
    r = chart(sym, "1d", "5m")
    q = r["indicators"]["quote"][0]
    bars = []
    for i, ts in enumerate(r.get("timestamp") or []):
        o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
        if None in (o, h, l, c):
            continue
        t = dt.datetime.fromtimestamp(ts, NY)
        if t.date() == now.date() and t + dt.timedelta(minutes=5) <= now and t.time() >= dt.time(9, 30):
            bars.append((t, o, h, l, c))
    return bars


def _minus(t, minutes):
    return (dt.datetime.combine(dt.date.today(), t) - dt.timedelta(minutes=minutes)).time()


def orb(now=None):
    now = now or dt.datetime.now(NY)
    sess = harmonogram_czas.granice_sesji(now.date())
    if sess is None:
        print("giełda w USA zamknięta (%s)" % now.strftime("%a %Y-%m-%d"))
        return
    close = sess[1]                      # 16:00, or 13:00 on a half day
    last_entry = _minus(close, 30)       # 15:30 (12:30 on a half day)
    flat_by = _minus(close, 5)           # 15:55 (12:55 on a half day)
    # runs until 10 minutes after the close so a position still open gets closed
    if not dt.time(9, 45) <= now.time() <= (dt.datetime.combine(now.date(), close) + dt.timedelta(minutes=10)).time():
        print("poza sesją USA (%s czasu NY)" % now.strftime("%a %H:%M"))
        return
    led = load_ledger()
    book = led["orb"]
    today = now.date().isoformat()
    close_stale(book, today, led)
    for sym in WATCHLIST:
        try:
            bars = today_bars(sym, now)
        except Exception as e:
            print("skip", sym, e)
            continue
        try:
            _orb_symbol(sym, bars, book, led, today, now, close, last_entry, flat_by)
        except Exception as e:  # one odd symbol must not lose what this run already sent
            print("błąd przy", sym, type(e).__name__, e)
    save_ledger(led)


def _exit_scan(bars, pos, flat_by):
    """First exit after the entry bar: by bar time, not list position (Yahoo can fill in gaps later)."""
    t_in = dt.datetime.fromisoformat(pos["bar_ts"]) if pos.get("bar_ts") else None
    later = [b for b in bars if b[0] > t_in] if t_in else bars[pos["bar"] + 1:]
    for t, o, h, l, c in later:
        if t.time() >= flat_by:
            return o, "zamknięcie przed końcem sesji"
        if o <= pos["stop"] or l <= pos["stop"]:
            return min(o, pos["stop"]), "stop-loss"
        if o >= pos["target"] or h >= pos["target"]:
            return max(o, pos["target"]), "cel osiągnięty"
    return None, None


def _close(book, led, sym, pos, exit_px, why, late=False):
    r_mult = (exit_px - pos["entry"]) / (pos["entry"] - pos["stop"])
    usd = (exit_px - pos["entry"]) * pos["shares"]
    pos.update({"exit": exit_px, "why": why, "R": r_mult, "usd": usd, "usdpln": usdpln(), "usdpln_nbp": nbp_usd(pos["date"])})
    book["closed"].append(pos)
    del book["open"][sym]
    save_ledger(led)
    why_txt = ("Sesja %s, zamknięta z opóźnieniem: " % pos["date"] if late else "") + why
    say_sygnal(notify.signal_html("SPRZEDAJ", sym, pos.get("name") or full_name(sym), exit_px, details=[
        "Powód: %s" % why_txt,
        ("Wynik: %+.2fR, %+.2f USD na %d akcjach" % (r_mult, usd, pos["shares"])).replace(".", ","),
        ("Po kosztach: %+.2f USD" % (usd - (pos["entry"] + exit_px) * COST_SIDE * pos["shares"])).replace(".", ",")
        + zl(usd - (pos["entry"] + exit_px) * COST_SIDE * pos["shares"]),
        belka_line(book["closed"], pos["date"][:4])]), html=True)


def close_stale(book, today, led):
    """A position left open by a missed run is closed from that day's own bars, so it still counts."""
    for sym, pos in list(book["open"].items()):
        if pos["date"] == today:
            continue
        day = dt.date.fromisoformat(pos["date"])
        sess = harmonogram_czas.granice_sesji(day)
        try:
            r = chart(sym, "1mo", "5m")
            q = r["indicators"]["quote"][0]
            bars = []
            for i, ts in enumerate(r.get("timestamp") or []):
                o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
                t = dt.datetime.fromtimestamp(ts, NY)
                if None not in (o, h, l, c) and t.date() == day and t.time() >= dt.time(9, 30):
                    bars.append((t, o, h, l, c))
        except Exception as e:
            print("nie udało się zamknąć starej pozycji", sym, e)
            continue
        if not bars or sess is None:
            pos.update({"exit": None, "why": "brak danych z końca sesji", "R": 0.0, "usd": 0.0})
            book["closed"].append(pos)
            del book["open"][sym]
            save_ledger(led)
            continue
        exit_px, why = _exit_scan(bars, pos, _minus(sess[1], 5))
        if exit_px is None:
            exit_px, why = bars[-1][4], "koniec sesji"
        _close(book, led, sym, pos, exit_px, why, late=True)


def _orb_symbol(sym, bars, book, led, today, now, close, last_entry, flat_by):
    n_or = OR_MIN // 5
    if len(bars) <= n_or:
        return
    pos = book["open"].get(sym)
    if pos is None and book["done"].get(sym) != today:
        hi = max(b[2] for b in bars[:n_or])
        lo = min(b[3] for b in bars[:n_or])
        for i in range(n_or, len(bars)):
            end = (bars[i][0] + dt.timedelta(minutes=5)).time()
            if end > last_entry:
                break
            if bars[i][4] > hi:
                entry = bars[i][4]
                stop = math.floor((hi + lo) / 2 * 100) / 100
                risk = entry - stop
                if risk <= 0.01:
                    break
                free = ACCOUNT_USD - sum(p["entry"] * p["shares"] for p in book["open"].values())
                shares = max(0, min(int(RISK_USD // risk), int(free // entry)))  # no leverage: real shares at XTB
                pos = {"symbol": sym, "date": today, "time": end.strftime("%H:%M"), "entry": entry,
                       "stop": stop, "target": round(entry + TARGET_R * risk, 2), "shares": shares,
                       "bar": i, "bar_ts": bars[i][0].isoformat()}
                try:  # mood at the moment of entry, recorded so the verdict can test it later
                    snap = sentiment.snapshot(sym)
                    pos["mood"] = snap["mood"]
                    pos["st_bull"], pos["st_bear"] = snap.get("st_bull"), snap.get("st_bear")
                    pos["news_score"] = snap.get("news_score")
                    mood_text = sentiment.line(snap)
                except Exception:
                    pos["mood"], mood_text = "brak danych", ""
                macro = makro.events(today)
                pos["macro"] = macro
                if macro:
                    mood_text += "\n⚠️ Dziś: " + ", ".join(macro)
                live = live_price(sym)   # the price when the signal goes out: measures the real slippage
                if live:
                    pos["cena_sygnal"] = live
                pos["kontekst"] = kontekst_rynku()   # R4: VIX, S&P 500 trend, sector breadth at the entry
                pos["branza"] = branza(sym)
                same = [s2 for s2, p2 in book["open"].items() if pos["branza"] and p2.get("branza") == pos["branza"]]
                book["open"][sym] = pos
                book["done"][sym] = today
                pos["name"] = full_name(sym)
                save_ledger(led)  # before the message, so a crash cannot make the next run send it again
                t_pl = dt.datetime.combine(dt.date.fromisoformat(today), end, NY).astimezone(WARSAW_TZ).strftime("%H:%M")
                extra = [ln for ln in mood_text.split("\n") if ln]
                size = ("%d akcji za %.0f USD, ryzyko ok. %.0f USD" % (shares, shares * entry, shares * risk) if shares
                        else "Brak wolnej gotówki na koncie %.0f USD: transakcja liczona tylko do statystyki (w R)" % ACCOUNT_USD)
                details = [size,
                           "Wybicie o %s w Nowym Jorku (%s w Polsce)" % (pos["time"], t_pl)]
                if len(same) >= 2:   # R7: several open positions in one sector move together
                    details.append("⚠️ Już %d otwarte pozycje w tej branży (%s): ryzyko się sumuje" % (
                        len(same), ", ".join(same)))
                day_r = sum(t["R"] for t in book["closed"] if t["date"] == today and t.get("R") is not None)
                if day_r <= DAY_LOSS_LIMIT_R:  # paper keeps trading for the statistics, the message says stop
                    pos["po_limicie"] = True
                    save_ledger(led)
                    details.append(("⛔ Dzienny limit straty osiągnięty (dziś %.1fR): na prawdziwym koncie dziś już "
                                    "nie wchodź" % day_r).replace(".", ","))
                try:   # 3.1: company results close to today (estimate from SEC filings)
                    import poranek
                    w = poranek.wyniki_blisko(sym, dt.date.fromisoformat(today))
                    if w:
                        details.append(w)
                except Exception:
                    pass
                late = (now - dt.datetime.combine(now.date(), end, NY)).total_seconds() / 60
                if late > 10:  # a missed run caught up: the price in the message is from the breakout
                    details.append("⚠️ Sygnał spóźniony o %d min, cena teraz może być inna" % late)
                say_sygnal(notify.signal_html("KUP", sym, pos["name"], entry, stop, pos["target"], details=details,
                    odds=odds(sym), extra=extra), html=True)
                break
    pos = book["open"].get(sym)
    if pos is None or pos["date"] != today:
        return
    exit_px, why = _exit_scan(bars, pos, flat_by)
    if exit_px is None and now.time() >= close and bars:
        exit_px, why = bars[-1][4], "koniec sesji"
    if exit_px is not None:
        _close(book, led, sym, pos, exit_px, why)


# ------------------------------------------------------------------------------ rotation
def rotation(force=False):
    led = load_ledger()
    rot = led["rotation"]
    closes = {}
    for sym in RISK_ETFS + ["IEF"]:
        try:
            r = chart(sym, "2y", "1d")
            adj = r["indicators"]["adjclose"][0]["adjclose"]
            closes[sym] = [x for x in adj if x]
        except Exception as e:
            print("skip", sym, e)
    month = dt.datetime.now(NY).strftime("%Y-%m")
    if rot["month"] == month and not force:
        print("rotacja na %s już ustalona: %s" % (month, ", ".join(rot["holdings"])))
        return
    mom = {s: c[-22] / c[-253] - 1 for s, c in closes.items() if s != "IEF" and len(c) > 253}
    ranked = sorted(mom, key=mom.get, reverse=True)
    new = [s for s in ranked[:3] if mom[s] > 0] or ["IEF"]
    old = rot["holdings"]
    if rot["holdings"]:  # mark the previous month to market
        prev = rot["history"][-1]
        ret = sum(closes[s][-1] / prev["prices"][s] - 1 for s in old if s in closes) / len(old)
        prev["return"] = ret
    rot["history"].append({"month": month, "holdings": new, "prices": {s: closes[s][-1] for s in new}})
    rot["holdings"], rot["month"] = new, month
    save_ledger(led)
    sells = [s for s in old if s not in new]
    buys = [s for s in new if s not in old]
    lines = ["ROTACJA ETF, %s" % month,
             "Trzymaj: %s (po %.0f USD papierowo)" % (", ".join(new), ROTATION_USD / len(new))]
    if sells:
        lines.append("SPRZEDAŻ: " + ", ".join(sells))
    if buys:
        lines.append("KUPNO: " + ", ".join("%s @ %.2f" % (s, closes[s][-1]) for s in buys))
    lines.append("Momentum 12 mies.: " + ", ".join("%s %+.0f%%" % (s, 100 * mom[s]) for s in ranked[:5]))
    lines.append("Reguła: 3 ETF-y z najlepszym momentum, przegląd raz w miesiącu. Nie porada inwestycyjna.")
    say("\n".join(lines))


# ------------------------------------------------------------------------------ statystyki
def _usd(x):
    return ("{:+,.0f} USD".format(x)).replace(",", " ").replace("-", "−")


def statystyki():
    """Per-company backtest statistics, the paper result so far and the 10% / 15% stop variants, to the chat."""
    o = statystyki_spolek.load_odds()
    if not o:
        print("brak paper/odds.json, uruchom statystyki_spolek.py")
        return
    led = load_ledger()
    cl = [t for t in led["orb"]["closed"] if t.get("exit") is not None]
    a = o["wszystko"]
    od, do = (dt.date.fromisoformat(x).strftime("%d.%m.%Y") for x in o["okres"])
    L = ["📊 <b>STATYSTYKI SPÓŁEK (reguła ORB)</b>", "",
         "🧪 <b>Backtest</b> %s–%s, %s transakcji na %d spółkach, po kosztach 0,02%%:" % (
             od, do, "{:,}".format(a["n"]).replace(",", " "), len(o["spolki"])),
         "trafione %d%%, wynik %s przy ryzyku 50 USD na transakcję" % (round(100 * a["win"]), _usd(a["usd"]["teraz"])), "",
         "🏢 <b>Spółki z listy bota</b> (transakcje, zyskowne, wynik):"]
    rows = sorted(WATCHLIST, key=lambda s: -o["spolki"].get(s, {"usd": {"teraz": -1e9}})["usd"]["teraz"])
    for sym in rows:
        s = o["spolki"].get(sym)
        if not s:
            continue
        live = [t for t in cl if t["symbol"] == sym]
        tail = ("; papier: %d tr., %s" % (len(live), _usd(sum(t["usd"] for t in live)))) if live else ""
        L.append("%s %s: %d tr., %d%%, %s%s" % ("🟩" if s["usd"]["teraz"] > 0 else "🟧", notify.esc(sym), s["n"],
                                              round(100 * s["win"]), _usd(s["usd"]["teraz"]), tail))
    L.append("<i>~30 transakcji na spółkę to mało: różnice między spółkami są w dużej części przypadkiem.</i>")
    if cl:
        wins = sum(t["usd"] > 0 for t in cl)
        gross = sum(t["usd"] for t in cl)
        cost = sum((t["entry"] + t["exit"]) * COST_SIDE * t["shares"] for t in cl)
        by_day = {}
        for t in cl:
            by_day[t["date"]] = by_day.get(t["date"], 0) + t["entry"] * t["shares"]
        L += ["", "📄 <b>Papier na żywo</b> %s–%s: %d transakcji, zyskowne %d (%d%%)" % (
                  cl[0]["date"][8:10] + "." + cl[0]["date"][5:7], cl[-1]["date"][8:10] + "." + cl[-1]["date"][5:7],
                  len(cl), wins, round(100 * wins / len(cl))),
              "wynik %s, po kosztach %s%s" % (_usd(gross), _usd(gross - cost), zl(gross - cost)),
              "z prowizją XTB ponad 100 tys. EUR obrotu miesięcznie: %s" % _usd(gross - cost - sum(xtb_prowizje(cl)[0].values())),
              belka_line(cl, cl[-1]["date"][:4]),
              "kupione akcje za średnio %s dziennie; od 24.12 tylko za wolną gotówkę z konta 5 000 USD" % _usd(sum(by_day.values()) / len(by_day)).lstrip("+"),
              "najgorsza transakcja %s, najlepsza %s" % (_usd(min(t["usd"] for t in cl)), _usd(max(t["usd"] for t in cl)))]
    L += ["", "🛑 <b>Stop-loss 10% lub 15% zamiast obecnego</b> (te same zakupy i cele):",
          "backtest: obecny %s, 10%% %s, 15%% %s" % (_usd(a["usd"]["teraz"]), _usd(a["usd"]["s10"]), _usd(a["usd"]["s15"])),
          "najgorsza pojedyncza strata: obecny %s, 10%% %s, 15%% %s" % (
              _usd(a["worst_usd"]["teraz"]), _usd(a["worst_usd"]["s10"]), _usd(a["worst_usd"]["s15"]))]
    try:
        pv = [r for r in statystyki_spolek.paper_variants(cl, lambda s: chart(s, "1mo", "5m")) if r["s10"] is not None]
        if pv:
            L.append("papier (%d zakończonych): obecny %s, 10%% %s, 15%% %s" % (
                len(pv), _usd(sum(r["teraz"] for r in pv)), _usd(sum(r["s10"] for r in pv)), _usd(sum(r["s15"] for r in pv))))
    except Exception as e:
        print("warianty papieru:", e)
    L += ["<i>W ciągu jednej sesji akcje rzadko spadają o 10%, więc taki stop prawie nie działa: strata rośnie, "
          "bo słabe pozycje trzymamy do końca dnia.</i>", "",
          "<i>Dane 5-minutowe są dostępne tylko z ostatnich miesięcy, nie z lat. Nie porada inwestycyjna.</i>"]
    say("\n".join(L), html=True)
    szanse(o)


def _r(x, d=2):
    return ("%+.*fR" % (d, x)).replace(".", ",").replace("-", "−")


def szanse(o=None):
    """The bot's probability account in one message (ideas 4, R2, R5, R6): expected value, where results come from
    (breakout hour, weekday), what trading days look like, a simulated month and the Kelly fraction."""
    o = o or statystyki_spolek.load_odds()
    if not o or "monte_carlo" not in o:
        print("brak rozkładów w paper/odds.json"); return
    a, d, mc = o["wszystko"], o["dni"], o["monte_carlo"]
    pct = lambda x: ("%d%%" % round(100 * x))
    L = ["📐 <b>RACHUNEK PRAWDOPODOBIEŃSTWA BOTA ORB</b> (backtest, %s transakcji)" % "{:,}".format(a["n"]).replace(",", " "), "",
         "⚖️ <b>Wartość oczekiwana</b> = trafienia × średni zysk − pudła × średnia strata",
         "= %s × %s − %s × %s = <b>%s</b> na transakcję" % (pct(a["win"]), _r(a["avg_win_R"]), pct(1 - a["win"]),
                                                            _r(-a["avg_loss_R"]).replace("+", ""), _r(a["avg_R"], 3)), ""]
    g = o["godziny"]
    L.append("🕘 <b>Godzina wybicia</b> (Nowy Jork): " + ", ".join(
        "%s %s" % (h[:2], _r(v["avg_R"])) for h, v in g.items() if v["n"] >= 100))
    t = o["dni_tygodnia"]
    L.append("📅 <b>Dzień tygodnia</b>: " + ", ".join("%s %s" % (k, _r(t[k]["avg_R"])) for k in ("pon", "wt", "śr", "czw", "pt") if k in t))
    L.append("<i>Różnice między godzinami i dniami to w dużej części przypadek: przy wielu porównaniach któreś zawsze "
             "wypadnie dobrze. Sprawdzamy je tylko na nowych sesjach.</i>")
    L += ["", "📆 <b>Dni handlu</b>: %d z %d na plusie (%s), średnio %s na transakcję w dniu" % (
              d["na_plusie"], d["n"], pct(d["na_plusie"] / d["n"]), _r(d["sredni_R"])),
          "najlepszy dzień %s, najgorszy %s, najdłuższa seria dni na minusie: %d" % (
              _r(d["najlepszy_R"]), _r(d["najgorszy_R"]), d["seria_strat"]), "",
          "🎲 <b>Symulacja miesiąca</b> (%d losowych dni z historii × %d transakcje, ryzyko %d USD, 4 000 prób):" % (
              mc["dni"], mc["transakcji_dziennie"], mc["ryzyko_usd"]),
          "szansa miesiąca na minusie: <b>%s</b>; typowo %s, zły miesiąc (5%%) %s, dobry (95%%) %s" % (
              pct(mc["szansa_straty"]), _usd(mc["mediana_usd"]), _usd(mc["zly_5proc_usd"]), _usd(mc["dobry_95proc_usd"])),
          "typowe obsunięcie w ciągu miesiąca: %s" % _usd(mc["typowe_obsuniecie_usd"]), "",
          "💼 <b>Kryterium Kelly'ego</b> (jaką część konta ryzykować): %s" % (
              "%.1f%%" % (100 * o["kelly"]) if o["kelly"] > 0 else "0% – przy ujemnej wartości oczekiwanej nie ryzykować nic"),
          "<i>To statystyka z przeszłości, nie prognoza. Nie porada inwestycyjna.</i>"]
    say("\n".join(L), html=True)


# ------------------------------------------------------------------------------ daily summary
def podsumowanie_dnia(day=None):
    """One message after the session: a traffic light, the day's paper result after costs, the month, the year's
    tax line, still-open positions and the IKE line ('nothing to do today' with the progress bar)."""
    day = day or dt.datetime.now(NY).date()
    led = load_ledger()
    cl = [t for t in led["orb"]["closed"] if t.get("exit") is not None]
    net = lambda t: t["usd"] - (t["entry"] + t["exit"]) * COST_SIDE * t["shares"]
    today = [t for t in cl if t["date"] == str(day)]
    month = [t for t in cl if t["date"][:7] == str(day)[:7]]
    d_net = sum(net(t) for t in today)
    m_net = sum(net(t) for t in month)
    light = "🟡" if not today or abs(d_net) < 0.5 else ("🟢" if d_net > 0 else "🔴")
    L = ["%s <b>Podsumowanie dnia %s</b>" % (light, day.strftime("%d.%m.%Y"))]
    if today:
        wins = [t for t in today if t["R"] > 0]
        best = max(today, key=net); worst = min(today, key=net)
        L += ["Bot ORB (papier): <b>%s</b>%s po kosztach" % (_usd(d_net), zl(d_net)),
              "Transakcji: %d, na plusie %d (%d%%)" % (len(today), len(wins), round(100 * len(wins) / len(today))),
              "Najlepsza: %s %s, najsłabsza: %s %s" % (best["symbol"], _usd(net(best)), worst["symbol"], _usd(net(worst)))]
    else:
        L.append("Bot ORB (papier): dziś bez zamkniętych transakcji")
    fees, cum = xtb_prowizje(cl)
    m_fee = sum(fees[id(t)] for t in month)
    L.append("Miesiąc: %s%s" % (_usd(m_net), zl(m_net)))
    turn = cum.get(str(day)[:7], 0)
    L.append("Obrót w miesiącu: %s tys. EUR (bez prowizji XTB do 100 tys.)" % format(round(turn / 1000), ",").replace(",", " "))
    if 0.8 * XTB_LIMIT_EUR <= turn < XTB_LIMIT_EUR:
        L.append("🟡 Obrót blisko limitu XTB: dalsze transakcje w tym miesiącu zapłacą 0,2% prowizji")
    sl, sn = poslizg(cl)
    if sn:
        L.append("Poślizg sygnału: średnio %s ceny (%d sygnałów; koszt w statystykach 0,02%%)" % (
            ("%+.2f%%" % sl).replace(".", ","), sn))
    if m_fee:
        L.append("⚠️ Z prowizją XTB ponad limit: <b>%s</b>%s w tym miesiącu" % (_usd(m_net - m_fee), zl(m_net - m_fee)))
    if led["orb"]["open"]:
        L.append("Otwarte: " + ", ".join(led["orb"]["open"]))
    L.append(belka_line(cl, day.year))
    try:
        import ike
        L += ["", ike.krotko(day)]
        seria = 0   # 1.8: an abnormal losing streak (longer than 9 in 10 simulated runs) says: check the strategy
        for t in reversed(led["orb"]["closed"]):
            if t.get("R") is None:
                continue
            if t["R"] < -0.5:
                seria += 1
            else:
                break
        if seria >= 8:
            L += ["⚠️ Bot ORB: %d stopów z rzędu, dłużej niż w 9 na 10 symulacji (/seria). Na prawdziwym koncie przerwa "
                  "do miesięcznego werdyktu." % seria]
    except Exception as e:
        print("ike:", e)
    L.append("<i>Papier, bez prawdziwych pieniędzy. Werdykt bota ORB: 28.01.2027.</i>")
    say("\n".join(L), html=True)


# ------------------------------------------------------------------------------ summary
def summary():
    led = load_ledger()
    cl = [t for t in led["orb"]["closed"] if t.get("exit") is not None]
    lines = ["PODSUMOWANIE"]
    if cl:
        wins = sum(t["R"] > 0 for t in cl)
        net = sum(t["usd"] - (t["entry"] + t["exit"]) * COST_SIDE * t["shares"] for t in cl)
        lines.append("ORB: %d transakcji, trafione %d (%.0f%%), razem %+.1fR, %+.0f USD, po kosztach %+.0f USD%s" % (
            len(cl), wins, 100 * wins / len(cl), sum(t["R"] for t in cl), sum(t["usd"] for t in cl), net, zl(net)))
        lines.append("(backtest: średnio -0,06R na transakcję)")
        lines.append(belka_line(cl, dt.date.today().year))
    else:
        lines.append("ORB: brak zamkniętych transakcji")
    hist = [h for h in led["rotation"]["history"] if "return" in h]
    if hist:
        eq = 1.0
        for h in hist:
            eq *= 1 + h["return"]
        lines.append("Rotacja: %d miesięcy, wynik %+.1f%%" % (len(hist), 100 * (eq - 1)))
    lines.append("Otwarte ORB: " + (", ".join(led["orb"]["open"]) or "brak"))
    say("\n".join(lines))
    if dt.date.today().weekday() == 4:  # E1: Friday's summary brings the week's lesson and the weekly chart
        import lekcje
        say(lekcje.lekcja(), html=True)
        try:   # weekly briefing: IKE funds, top VWCE companies, SEC filings, news mood (information only)
            import raport_tygodniowy
            say(raport_tygodniowy.tekst(), html=True)
        except Exception as e:
            print("raport_tygodniowy: %s" % e)
        try:   # 5.7 and 6.6: the week's discipline score and one question about how the plan feels
            import dyscyplina
            say(dyscyplina.zgodnosc() + "\n\n❓ Pytanie tygodnia: czy coś w tym tygodniu Cię zestresowało albo zajęło za "
                "dużo czasu? Odpisz jednym zdaniem, a dopasujemy plan.", html=True)
        except Exception as e:
            print("dyscyplina: %s" % e)
        try:   # learning games score, only when something was played
            import gry
            t = gry.podsumowanie()
            if t:
                say(t, html=True)
        except Exception as e:
            print("gry: %s" % e)
        try:
            import wykresy
            p, a, b, spy = wykresy.rysuj()
            cap = "📈 <b>Wykres tygodnia</b>" + ("\n🤖 Bot ORB (papier): %+.0f USD po kosztach, %+.0f USD z prowizją XTB" % (
                a[-1][1], b[-1][1]) if a else "")
            if a and spy:   # the bot against simply holding the S&P 500 with the same 5 000 USD
                lepszy = "bot lepszy" if a[-1][1] > spy[-1][1] else "trzymanie S&amp;P 500 lepsze"
                cap += "\n📊 Te same 5 000 USD w S&amp;P 500: %+.0f USD → <b>%s</b> o %.0f USD" % (
                    spy[-1][1], lepszy, abs(a[-1][1] - spy[-1][1]))
            notify.telegram_file(p, cap)
        except Exception as e:
            print("wykres:", e)
        try:   # weekly: does the StockTwits mood echo or lead the price?
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "nastroje"))
            import analiza_nastrojow
            say(analiza_nastrojow.raport(), html=True)
        except Exception as e:
            print("nastroje:", e)
        try:   # weekly: the shadow variants, judged only after 60 sessions (cien/REGULA.md)
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "cien"))
            import cien
            if os.path.exists(cien.PLIK):
                say(cien.raport(json.load(open(cien.PLIK))), html=True)
        except Exception as e:
            print("cien:", e)
        try:   # weekly: is the assumed 0.02% a side close to the real spread?
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "spread"))
            import spread
            if os.path.exists(spread.PLIK):
                say(spread.raport(json.load(open(spread.PLIK))), html=True)
        except Exception as e:
            print("spread:", e)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "collect":
        sentiment.collect(WATCHLIST)
        print("nastroje zapisane dla %d spółek" % len(WATCHLIST))
    elif cmd == "orb":
        orb()
    elif cmd == "rotation":
        rotation(force="--force" in sys.argv)
    elif cmd == "summary":
        summary()
    elif cmd == "statystyki":
        statystyki()
    elif cmd == "dzien":
        if spokojnie() and dt.date.today().weekday() != 4:
            print("tryb spokojny: podsumowanie dnia tylko w piątki")
        else:
            podsumowanie_dnia()
    elif cmd == "szanse":
        szanse()
    elif cmd in ("ike", "ike-stan"):  # the IKE/IKZE plan assistant (ike.py) shares this workflow and its secrets
        import ike
        ike.dzien() if cmd == "ike" else ike.stan()
    elif cmd == "cel":  # where messages go now; the log says only group or private chat, never the number
        chat = (os.environ.get("TELEGRAM_CHAT_ID") or "").strip()
        print("grupa:", "tak" if chat.startswith("-") else "nie (prywatny czat)")
        notify.telegram("✅ Test: wiadomości bota trafiają tutaj.")
    elif cmd == "grupa":  # find the Telegram group the bot was added to and send its number privately
        notify.report_groups()
    elif cmd == "demo":  # one example of each message, to see the format
        say(notify.signal_html("KUP", "XOM", full_name("XOM"), 155.35, 154.50, 157.05, details=[
            "PRZYKŁAD wyglądu wiadomości, to nie jest sygnał", "58 akcji, ryzyko ok. 49 USD",
            "Wybicie o 10:05 w Nowym Jorku (16:05 w Polsce)"], odds=odds("XOM"),
            extra=["Nastroje: pozytywny; StockTwits 71% byków (5/7)"]), html=True)
        say(notify.signal_html("SPRZEDAJ", "XOM", full_name("XOM"), 157.05, details=[
            "PRZYKŁAD wyglądu wiadomości, to nie jest sygnał", "Powód: cel osiągnięty",
            "Wynik: +2,00R, +98,60 USD na 58 akcjach"]), html=True)
    else:
        print(__doc__)
        sys.exit(2)
    if os.environ.get("GITHUB_ACTIONS"):  # a status file the next commit carries back, no secrets in it
        status = os.path.join(HERE, os.environ.get("STATUS_FILE", "status/last-run.txt"))
        os.makedirs(os.path.dirname(status), exist_ok=True)
        with open(status, "w") as f:
            f.write("%s UTC  job=%s\n" % (dt.datetime.utcnow().strftime("%Y-%m-%d %H:%M"), cmd))
            f.write("wyslane: %s\n" % (", ".join(SENT) or "nic"))
            for e in FAILED:
                f.write("blad: %s\n" % e)
    if FAILED and os.environ.get("GITHUB_ACTIONS"):
        print("BŁĄD: %d wiadomości nie dotarło, sprawdź sekrety Telegrama" % len(FAILED), file=sys.stderr)
        sys.exit(1)
