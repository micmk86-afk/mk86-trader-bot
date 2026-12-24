"""Private data never goes public: prywatne/ is ignored, nothing private is tracked, no amounts in the log."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
pliki = subprocess.run(["git", "ls-files"], cwd=HERE, capture_output=True, text=True).stdout.split()
assert not [p for p in pliki if p.startswith("prywatne/") or p in ("paper/ike.json", "paper/dyscyplina.json")], "prywatny plik w repozytorium"
assert subprocess.run(["git", "check-ignore", "-q", "prywatne/ike.json"], cwd=HERE).returncode == 0, "prywatne/ nie jest ignorowane"
import ike, dyscyplina
assert "prywatne" in ike.PLIK and "prywatne" in dyscyplina.PLIK
src = open(os.path.join(HERE, "ike.py")).read()
assert "tekst))" not in src.replace("notify.send(tekst", ""), "ike.py drukuje treść wiadomości do publicznego logu"
print("test_prywatne: OK")
