#!/usr/bin/env python3
"""News and social-media mood for a ticker, from two free public sources:

  * Yahoo Finance headline RSS, scored with a small finance word list (positive vs negative words)
  * StockTwits, where users tag their own posts Bullish or Bearish

  python3 sentiment.py TSLA NVDA      print the mood now
  python3 sentiment.py collect        save today's mood for the watchlist in paper/sentiment.json

Why it is only collected and shown, not used to trade: free sources give no reliable history, so it
cannot be backtested. Studies find social mood predicts returns weakly and briefly, and the crowd is
often most bullish at the top. So the bot records the mood next to every paper signal, and the monthly
verdict checks whether trades with a good mood did better than trades with a bad one. Only if that holds
up over hundreds of trades would it be worth using.
"""
import datetime as dt
import email.utils
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "paper", "sentiment.json")
UA = {"User-Agent": "Mozilla/5.0"}

# a short finance word list in the spirit of Loughran-McDonald (stems; matched at word starts)
POS = ("beat", "beats", "surge", "soar", "jump", "rally", "record", "upgrade", "outperform", "raise",
       "raises", "growth", "strong", "profit", "gain", "bullish", "buy", "approval", "approved", "wins",
       "win", "partnership", "deal", "expands", "tops", "boost", "rebound", "higher", "optimis")
NEG = ("miss", "misses", "plunge", "slump", "fall", "falls", "drop", "drops", "sink", "tumble",
       "downgrade", "underperform", "cut", "cuts", "loss", "weak", "lawsuit", "probe", "investigat",
       "recall", "bearish", "sell", "fraud", "bankrupt", "warn", "layoff", "decline", "lower", "halt",
       "delay", "fine", "fined", "crash", "fear", "concern", "pessimis", "called off", "cancel")


def _get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read()


def word_score(text):
    t = " " + re.sub(r"[^a-z ]", " ", text.lower()) + " "
    pos = sum(len(re.findall(r" %s" % w, t)) for w in POS)
    neg = sum(len(re.findall(r" %s" % w, t)) for w in NEG)
    return pos - neg


def headlines(sym, hours=24):
    url = "https://feeds.finance.yahoo.com/rss/2.0/headline?s=%s&region=US&lang=en-US" % sym
    root = ET.fromstring(_get(url))
    now = dt.datetime.now(dt.timezone.utc)
    out = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        when = it.findtext("pubDate")
        try:
            t = email.utils.parsedate_to_datetime(when)
        except (TypeError, ValueError):
            continue
        if now - t <= dt.timedelta(hours=hours):
            out.append({"time": t.isoformat(), "title": title,
                        "score": word_score(title + " " + (it.findtext("description") or ""))})
    return out


def stocktwits(sym):
    d = json.loads(_get("https://api.stocktwits.com/api/2/streams/symbol/%s.json" % sym))
    bull = bear = 0
    for m in d.get("messages", []):
        s = ((m.get("entities") or {}).get("sentiment") or {}).get("basic")
        bull += s == "Bullish"
        bear += s == "Bearish"
    return {"bull": bull, "bear": bear, "posts": len(d.get("messages", []))}


def snapshot(sym):
    """Everything known about the mood now. Missing sources are reported, never guessed."""
    snap = {"symbol": sym, "time": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}
    try:
        hs = headlines(sym)
        snap["news_count"] = len(hs)
        snap["news_score"] = sum(h["score"] for h in hs)
        snap["top_news"] = [h["title"] for h in hs[:3]]
    except Exception as e:
        snap["news_error"] = type(e).__name__
    try:
        st = stocktwits(sym)
        snap.update({"st_bull": st["bull"], "st_bear": st["bear"], "st_posts": st["posts"]})
        tagged = st["bull"] + st["bear"]
        snap["st_bull_pct"] = round(100 * st["bull"] / tagged) if tagged else None
    except Exception as e:
        snap["st_error"] = type(e).__name__
    snap["mood"] = mood(snap)
    return snap


def mood(s):
    """positive / negative / neutral: both sources must not disagree, a single source decides alone."""
    votes = []
    if s.get("news_count"):
        votes.append(1 if s["news_score"] > 0 else -1 if s["news_score"] < 0 else 0)
    if s.get("st_bull_pct") is not None and (s.get("st_bull", 0) + s.get("st_bear", 0)) >= 5:
        votes.append(1 if s["st_bull_pct"] >= 65 else -1 if s["st_bull_pct"] <= 40 else 0)
    if not votes:
        return "brak danych"
    if all(v >= 0 for v in votes) and any(v > 0 for v in votes):
        return "pozytywny"
    if all(v <= 0 for v in votes) and any(v < 0 for v in votes):
        return "negatywny"
    return "neutralny"


def line(s):
    """One line for a Telegram message."""
    parts = ["Nastroje: %s" % s["mood"]]
    if s.get("st_bull_pct") is not None:
        parts.append("StockTwits %d%% byków (%d/%d)" % (s["st_bull_pct"], s["st_bull"], s["st_bull"] + s["st_bear"]))
    if s.get("news_count"):
        parts.append("wiadomości 24h: %d, wydźwięk %+d" % (s["news_count"], s["news_score"]))
    out = "; ".join(parts)
    if s.get("top_news"):
        out += "\n📰 " + s["top_news"][0][:140]
    return out


def collect(symbols):
    data = {}
    if os.path.exists(STORE):
        with open(STORE) as f:
            data = json.load(f)
    day = dt.date.today().isoformat()
    data[day] = {s: snapshot(s) for s in symbols}
    for k in sorted(data)[:-60]:  # keep 60 days
        del data[k]
    os.makedirs(os.path.dirname(STORE), exist_ok=True)
    with open(STORE, "w") as f:
        json.dump(data, f, indent=1)
    return data[day]


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["collect"]:
        from paper import WATCHLIST
        snaps = collect(WATCHLIST)
        for s in snaps.values():
            print("%-6s %s" % (s["symbol"], line(s).replace("\n", "  ")))
    elif args:
        for sym in args:
            s = snapshot(sym.upper())
            print("%-6s %s" % (s["symbol"], line(s)))
    else:
        print(__doc__)
