"""Test listy Top Picks na sztucznych cenach: równe kwoty, koszty, dywidendy przez adjclose, brak ceny, WIG i ETF."""
import datetime as dt, json, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "top_picks")]
import sledz

D = dt.date
fake = {"AAA.WA": [(D(2026, 12, 30), 100.0), (D(2027, 3, 1), 120.0)],   # +20%
        "BBB.WA": [(D(2026, 12, 30), 50.0), (D(2027, 3, 1), 45.0)],     # -10%
        "CCC.WA": [(D(2027, 1, 5), 10.0), (D(2027, 3, 1), 30.0)],       # no start price: left out
        sledz.ETF: [(D(2026, 12, 30), 100.0), (D(2027, 1, 4), 101.0), (D(2027, 3, 1), 103.0)]}
sledz.history = lambda s: fake.get(s, [])
sledz.CFG["listy"] = {"Test": {"spolki": ["AAA", "BBB", "CCC"], "pelna": True}}
sledz.WIG_FILE = os.path.join(tempfile.mkdtemp(), "wig.json")
json.dump({"2026-12-30": 1000.0, "2027-03-01": 1040.0}, open(sledz.WIG_FILE, "w"))

w = sledz.wyniki(D(2027, 3, 1))
l = w["listy"]["Test"]
assert abs(w["wig"] - 0.04) < 1e-9 and abs(w["etf"] - 0.03) < 1e-9, w
assert l["spolek"] == 2 and l["brak"] == ["CCC"], l
assert abs(l["wynik"] - (1.05 * 0.998 ** 2 - 1)) < 1e-9, l          # mean(+20%, -10%) = +5%, minus 0.2% twice
assert l["lepsze_od_wig"] == 1 and w["bench_name"] == "WIG"
t = sledz.tekst(w, D(2027, 3, 1)); assert "✅ <b>Test</b>" in t and "bez ceny: CCC" in t, t
assert sledz.tekst(sledz.wyniki(D(2027, 1, 1)), D(2027, 1, 1)) is None   # no 2027 session yet: no message
json.dump({"2027-03-01": 1040.0}, open(sledz.WIG_FILE, "w"))           # WIG start close missing: ETF decides
w = sledz.wyniki(D(2027, 3, 1)); assert w["bench_name"].startswith("ETF") and abs(w["bench"] - 0.03) < 1e-9
assert "WERDYKT" in sledz.tekst(sledz.wyniki(D(2028, 1, 3)), D(2028, 1, 3))
print("test_top_picks: OK")
