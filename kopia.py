"""Kopia zapasowa (pomysł 5) i dziennik transakcji CSV (R8).

python3 kopia.py             tworzy kopia/ z paper/*.json, top_picks/wig.json, status/ i dziennik.csv (do artefaktu GitHuba)
python3 kopia.py --sprawdz   sprawdza, czy pliki stanu dają się wczytać i są spójne (używane też w skanie)
python3 kopia.py --wyslij    wysyła dziennik.csv na grupę (komenda /dziennik)
"""
import csv, json, os, shutil, sys, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
PLIKI = ["paper/ledger.json", "paper/ike.json", "paper/odds.json", "paper/sentiment.json", "top_picks/wig.json",
         "status/telegram-offset.txt"]
POLA = ["date", "time", "symbol", "entry", "stop", "target", "exit", "why", "shares", "R", "usd", "usdpln",
        "usdpln_nbp", "cena_sygnal", "mood", "macro", "po_limicie", "kontekst"]


def dziennik(path):
    led = json.load(open(os.path.join(HERE, "paper", "ledger.json")))
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(POLA)
        for t in sorted(led["orb"]["closed"], key=lambda t: (t["date"], t.get("time", ""))):
            row = []
            for k in POLA:
                v = t.get(k, "")
                if isinstance(v, (list, dict)):
                    v = json.dumps(v, ensure_ascii=False)
                elif isinstance(v, float):
                    v = ("%.4f" % v).replace(".", ",")   # Polish Excel reads commas
                row.append(v)
            w.writerow(row)
    return path


def sprawdz():
    """State files load and agree: closed trades complete, no trade bought more than the cash, IKE units ≥ 0."""
    bledy = []
    for p in PLIKI:
        fp = os.path.join(HERE, p)
        if os.path.exists(fp) and p.endswith(".json"):
            try:
                json.load(open(fp))
            except Exception as e:
                bledy.append("%s: nie da się wczytać (%s)" % (p, type(e).__name__))
    try:
        led = json.load(open(os.path.join(HERE, "paper", "ledger.json")))
        for t in led["orb"]["closed"]:
            if t.get("exit") is None or t.get("R") is None:
                bledy.append("transakcja bez wyniku: %s %s" % (t.get("symbol"), t.get("date")))
            if t["date"] >= "2026-12-24" and t["entry"] * t.get("shares", 0) > 5000.01:
                bledy.append("zakup ponad gotówkę: %s %s" % (t["symbol"], t["date"]))
        for s, p in led["orb"]["open"].items():
            if p["date"] < (dt.date.today() - dt.timedelta(days=4)).isoformat():
                bledy.append("pozycja otwarta od dawna: %s %s" % (s, p["date"]))
    except FileNotFoundError:
        pass
    ike_p = os.path.join(HERE, "paper", "ike.json")
    if os.path.exists(ike_p):
        st = json.load(open(ike_p))["stan"]
        if any(v < 0 for v in st.get("jednostki", {}).values()):
            bledy.append("IKE: ujemna liczba jednostek")
    return bledy


def kopia():
    out = os.path.join(HERE, "kopia")
    shutil.rmtree(out, ignore_errors=True)
    for p in PLIKI:
        fp = os.path.join(HERE, p)
        if os.path.exists(fp):
            os.makedirs(os.path.dirname(os.path.join(out, p)), exist_ok=True)
            shutil.copy2(fp, os.path.join(out, p))
    dziennik(os.path.join(out, "dziennik.csv"))
    print("kopia gotowa:", sorted(os.listdir(out)))


if __name__ == "__main__":
    if "--sprawdz" in sys.argv:
        b = sprawdz()
        print("stan: OK" if not b else "\n".join(b))
        sys.exit(1 if b else 0)
    elif "--wyslij" in sys.argv:
        import notify
        p = dziennik(os.path.join(HERE, "status", "dziennik.csv"))
        notify.telegram_file(p, "🗂 <b>Dziennik transakcji</b> (papier, plik do Excela)", kind="document")
    else:
        kopia()
