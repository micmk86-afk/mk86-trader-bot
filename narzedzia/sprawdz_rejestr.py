"""Checks rejestr.json: every entry's results file exists, and its folder's rule file (REGULA*.md) reached git before the results file.
  python3 narzedzia/sprawdz_rejestr.py      prints entries where the rule is missing or arrived with/after the results.
Limit: it sees only when a file first reached git, not a section appended later to an existing REGULA.md (e.g. godzina D)."""
import glob, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pierwszy_commit(sciezka):
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ct", "--", sciezka], cwd=ROOT, capture_output=True, text=True).stdout.split()
    return int(out[-1]) if out else None


def main():
    rej = json.load(open(os.path.join(ROOT, "rejestr.json")))
    problemy, ok = [], 0
    for r in rej:
        plik = r.get("plik")
        if not plik:
            continue
        if not os.path.exists(os.path.join(ROOT, plik)):
            problemy.append("brak pliku: %s (%s)" % (plik, r.get("data"))); continue
        if os.path.basename(plik).startswith("REGULA"):      # a live test: the entry points at its rule, results come later
            ok += 1; continue
        reguly = glob.glob(os.path.join(ROOT, os.path.dirname(plik), "REGULA*.md"))
        if not reguly:
            problemy.append("brak reguły w folderze: %s" % plik); continue
        tw = pierwszy_commit(plik)
        tr = min(t for t in (pierwszy_commit(os.path.relpath(x, ROOT)) for x in reguly) if t) if any(pierwszy_commit(os.path.relpath(x, ROOT)) for x in reguly) else None
        if tw and tr and tr < tw:
            ok += 1
        else:
            problemy.append("reguła razem z wynikiem lub później: %s" % plik)
    print("wpisów z regułą przed wynikiem: %d; do sprawdzenia: %d" % (ok, len(problemy)))
    for p in sorted(set(problemy)):
        print(" -", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
