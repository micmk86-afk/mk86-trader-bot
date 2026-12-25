import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import yt_kanaly as Y
xml = """<feed><entry><yt:videoId>abcdefghijk</yt:videoId><title>Spadki &amp; okazje</title><published>2026-12-24T10:00:00+00:00</published></entry>
<entry><yt:videoId>zzzzzzzzzzz</yt:videoId><title>Stary film</title><published>2026-11-01T10:00:00+00:00</published></entry></feed>"""
r = Y.parsuj(xml, 7, dt.datetime(2026, 12, 25, 12))
assert r == [("2026-12-24", "Spadki & okazje", "https://youtu.be/abcdefghijk")], r
f = Y.nowe(pobierz=lambda cid: xml if cid == "UCCJJbk-s8G0HM-3IK9CnzEg" else "", dni=3650)
assert f and f[0][0] == "Kacper Snela", f
t = Y.tekst(f)
assert "Spadki &amp; okazje" in t and "youtu.be/abcdefghijk" in t, t
assert Y.tekst([]) == ""
f2 = Y.nowe(pobierz=lambda cid: (_ for _ in ()).throw(OSError("x")))
assert f2 == []
print("test_yt_kanaly: OK")
