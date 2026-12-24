"""Dress rehearsal of the IKE assistant on future dates: nothing is sent, state is kept in a scratch copy."""
import sys, os, datetime as dt, re, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ike, notify
ike.PLIK = os.path.join(tempfile.mkdtemp(), "ike.json")
if os.path.exists(ike.PLIK): os.remove(ike.PLIK)
wyslane = []
notify.send = lambda t, html=False, **k: wyslane.append(t)
notify.telegram_file = lambda p, cap="", **k: wyslane.append("[PLIK] " + os.path.basename(p) + " " + cap)
czysc = lambda t: re.sub(r"<[^>]+>", "", t)
for d in ["2027-01-08", "2027-01-11", "2027-01-15", "2027-02-10", "2027-02-12"]:
    dzis = dt.date.fromisoformat(d)
    wyslane.clear()
    print("=" * 70, "\n", d, dzis.strftime("%A"))
    print("[linijka dnia]", czysc(ike.krotko(dzis)))
    ike.dzien(dzis)
    for w in wyslane: print("[WIADOMOŚĆ]\n" + czysc(w))
    if d == "2027-01-11":
        print("[/kupione]", czysc(ike.potwierdz_zakup(ike.wczytaj(), [])))
