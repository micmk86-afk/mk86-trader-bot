import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "wiadomosci"))
import zbieraj as z
X = b"""<rss><channel><item><title>Stocks rally to record high</title><description>Strong gains</description></item>
<item><title>Fears of recession as markets fall</title><description></description></item></channel></rss>"""
w = z.przetworz(X)
assert w["artykulow"] == 2 and w["poz"] == 5 and w["neg"] == 3, w
assert abs(w["nastroj"] - 0.25) < 0.01
print("test_wiadomosci: OK")
