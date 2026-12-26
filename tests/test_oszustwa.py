import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oszustwa
assert "🔴" in oszustwa.ocena("AI arbitrage bot: deploy smart contract, fund with 0.5 ETH, $3,037/day, guide tr.ee/x")
assert "🔴" in oszustwa.ocena("Grok Bot Signal Room PEPECLAUS SOL memecoin, Treści utworzone przez SI, komentarze są wyłączone, paper session")
assert "🟢" in oszustwa.ocena("strategia: kup SPY gdy cena nad SMA200, koszty 0,1%, test 2010-2026 vs kupno i trzymanie")
assert "Wklej" in oszustwa.ocena("")
print("test_oszustwa: OK")
