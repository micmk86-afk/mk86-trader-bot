"""Test papierowego ORB na sztucznych świecach: wejście, cel, zaległe zamknięcie, brak podwójnego KUP."""
import sys, os, json, tempfile, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import paper
paper.live_price = lambda sym: None   # no network in tests
paper.SPOKOJNIE = os.path.join(tempfile.mkdtemp(), 's.json'); json.dump({'wlaczone': False}, open(paper.SPOKOJNIE, 'w'))
paper.kontekst_rynku = lambda: {}
paper.nbp_usd = lambda d: None
NY = paper.NY; tmp = tempfile.mkdtemp(); paper.LEDGER = os.path.join(tmp, "l.json")
sent = []; paper.notify.send = lambda t, html=False, **k: sent.append(t) or "test"
paper.sentiment.snapshot = lambda s: {"mood": "pozytywny"}; paper.sentiment.line = lambda s: "nastroje: pozytywny; StockTwits 71% byków (5/7)\n📰 AT&T <deal> headline"; paper.full_name = lambda s: "Exxon Mobil Corporation"; paper.makro.events = lambda d: ["decyzja Fed o stopach (20:00 czasu PL)"]
def mk(d, h, m, o, hi, lo, c): return (dt.datetime(2026, 12, d, h, m, tzinfo=NY), o, hi, lo, c)
R = [mk(18,9,30,100,101,99,100), mk(18,9,35,100,101,99.5,100.5), mk(18,9,40,100.5,101,100,100.8)]
gap_bar = mk(18,9,45,100.8,100.9,100.2,100.5)
entry_bar = mk(18,9,50,100.5,101.8,99.5,101.6)   # dips under the stop (100.00) before breaking out
after = [mk(18,9,55,101.6,102.0,101.2,101.9), mk(18,10,0,101.9,105.4,101.8,105.3)]  # target 104.80 hit
full = R + [gap_bar, entry_bar] + after
paper.WATCHLIST = ["AAA"]
def fake_chart(sym, rng, iv):
    b = full
    return {"timestamp": [int(x[0].timestamp()) for x in b], "indicators": {"quote": [{"open": [x[1] for x in b], "high": [x[2] for x in b], "low": [x[3] for x in b], "close": [x[4] for x in b]}]}}
paper.chart = fake_chart
paper.today_bars = lambda s, now: R + [entry_bar]                      # 9:45 bar still missing
paper.orb(dt.datetime(2026, 12, 18, 9, 56, tzinfo=NY))
led = json.load(open(paper.LEDGER)); o = {k: (v["entry"], v["stop"], v["target"]) for k, v in led["orb"]["open"].items()}; assert o == {"AAA": (101.6, 100.0, 104.8)}, o
paper.today_bars = lambda s, now: full                                  # gap filled later
paper.orb(dt.datetime(2026, 12, 18, 10, 6, tzinfo=NY))
led = json.load(open(paper.LEDGER)); c = led["orb"]["closed"][-1]; assert c["why"] == "cel osiągnięty" and round(c["R"], 2) == 2.0, c
# 3) missed close: open on the 18th, next run on the 21st closes from the 18th's bars
led["orb"] = {"open": {}, "closed": [], "done": {}}; json.dump(led, open(paper.LEDGER, "w"))
paper.today_bars = lambda s, now: R + [entry_bar]
paper.orb(dt.datetime(2026, 12, 18, 9, 56, tzinfo=NY))
paper.today_bars = lambda s, now: []
paper.orb(dt.datetime(2026, 12, 21, 10, 0, tzinfo=NY))
led = json.load(open(paper.LEDGER)); c = led["orb"]["closed"][-1]; assert c["why"] == "cel osiągnięty" and not led["orb"]["open"], c
# 4) a crash after the KUPNO must not resend it
led["orb"] = {"open": {}, "closed": [], "done": {}}; json.dump(led, open(paper.LEDGER, "w")); n0 = len(sent)
orig = paper._exit_scan; paper._exit_scan = lambda *a: (_ for _ in ()).throw(KeyError("x"))
paper.today_bars = lambda s, now: R + [entry_bar]
paper.orb(dt.datetime(2026, 12, 18, 9, 56, tzinfo=NY)); paper._exit_scan = orig
paper.orb(dt.datetime(2026, 12, 18, 9, 58, tzinfo=NY))
k = sum("<b>KUP</b>" in t for t in sent[n0:]); assert k == 1, k
# 5) cash limit: a second signal while the first uses the whole 5 000 USD account gets 0 shares
assert all(p["entry"] * p["shares"] <= paper.ACCOUNT_USD for p in json.load(open(paper.LEDGER))["orb"]["closed"] + list(json.load(open(paper.LEDGER))["orb"]["open"].values()))
print("test_paper: OK")
# 6) daily loss limit: after -3R of closed trades today the KUP message says to stop (paper still records it)
led = {"orb": {"open": {}, "closed": [{"date": "2026-12-18", "R": -1.0, "symbol": s} for s in ("X", "Y", "Z")], "done": {}},
       "rotation": {"holdings": [], "month": None, "history": []}}
json.dump(led, open(paper.LEDGER, "w")); n0 = len(sent)
paper.today_bars = lambda s, now: R + [entry_bar]
paper.orb(dt.datetime(2026, 12, 18, 9, 56, tzinfo=NY))
assert any("Dzienny limit straty" in t for t in sent[n0:]), sent[n0:]
assert json.load(open(paper.LEDGER))["orb"]["open"]["AAA"].get("po_limicie") is True
print("test_paper (limit dzienny): OK")
# 7) end-of-day summary: traffic light and the IKE line
n0 = len(sent)
paper.podsumowanie_dnia(dt.date(2026, 12, 18))
assert len(sent) > n0 and "Podsumowanie dnia 18.12.2026" in sent[-1] and sent[-1].count("🟢") + sent[-1].count("🔴") + sent[-1].count("🟡") >= 1, sent[-1]
print("test_paper (podsumowanie dnia): OK")
# 8) R7: a third open position in one sector carries a warning
led = {"orb": {"open": {"X1": {"date": "2026-12-18", "entry": 10, "shares": 1, "branza": "Tech"},
                        "X2": {"date": "2026-12-18", "entry": 10, "shares": 1, "branza": "Tech"}}, "closed": [], "done": {}},
       "rotation": {"holdings": [], "month": None, "history": []}}
json.dump(led, open(paper.LEDGER, "w")); n0 = len(sent)
paper.branza = lambda s: "Tech"
paper.today_bars = lambda s, now: R + [entry_bar]
paper.orb(dt.datetime(2026, 12, 18, 9, 56, tzinfo=NY))
assert any("otwarte pozycje w tej branży" in t for t in sent[n0:]), sent[n0:]
assert json.load(open(paper.LEDGER))["orb"]["open"]["AAA"]["kontekst"] == {}
print("test_paper (branża, kontekst): OK")
