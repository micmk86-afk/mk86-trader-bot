"""Private state (IKE amounts, trade journal) kept OUT of the public repository.

The files live in prywatne/ (ignored by git). Between runs GitHub Actions keeps them in the repository's cache, which
outsiders cannot download; nothing about them is printed, because Actions logs of a public repository are public.
Every Sunday (and on /kopia) the bot sends them as one file to your Telegram chat. If the cache is ever lost, send
that file back to the bot with the caption /przywroc and it restores the state.
"""
import datetime as dt, json, os, urllib.request

import notify

HERE = os.path.dirname(os.path.abspath(__file__))
KAT = os.path.join(HERE, "prywatne")
PLIKI = ("ike.json", "dyscyplina.json", "pozycje.json")
META = os.path.join(KAT, "meta.json")


def sciezka(nazwa):
    return os.path.join(KAT, nazwa)


def paczka():
    out = {}
    for n in PLIKI:
        if os.path.exists(sciezka(n)):
            out[n] = json.load(open(sciezka(n)))
    return out


def wyslij_kopie(dzis=None):
    """Send the private state as one JSON file to the Telegram chat; False when there is nothing to send."""
    p = paczka()
    if not p:
        return False
    dzis = dzis or dt.date.today()
    tmp = os.path.join(KAT, "kopia-bota-%s.json" % dzis.isoformat())
    json.dump(p, open(tmp, "w"), ensure_ascii=False, indent=1)
    try:
        notify.telegram_file(tmp, "🔐 Kopia Twojego stanu IKE i dziennika (tylko na tym czacie, nie w repozytorium). "
                                  "Zachowaj ją. Gdyby bot ją zgubił, wyślij mu ten plik z podpisem /przywroc.",
                             kind="document")
    finally:
        os.remove(tmp)
    m = json.load(open(META)) if os.path.exists(META) else {}
    m["kopia"] = dzis.isoformat()
    json.dump(m, open(META, "w"))
    return True


def kopia_tygodniowa(teraz=None):
    """Sunday evening: one backup a week."""
    teraz = teraz or dt.datetime.now()
    m = json.load(open(META)) if os.path.exists(META) else {}
    if teraz.weekday() != 6 or teraz.hour < 18 or m.get("kopia") == teraz.date().isoformat():
        return False
    return wyslij_kopie(teraz.date())


def przywroc(file_id):
    """Restore from a backup file sent to the bot; returns the restored file names."""
    token = os.environ["TELEGRAM_BOT_TOKEN"].strip()
    with urllib.request.urlopen("https://api.telegram.org/bot%s/getFile?file_id=%s" % (token, file_id), timeout=20) as r:
        path = json.loads(r.read())["result"]["file_path"]
    with urllib.request.urlopen("https://api.telegram.org/file/bot%s/%s" % (token, path), timeout=30) as r:
        dane = json.loads(r.read())
    os.makedirs(KAT, exist_ok=True)
    ok = []
    for n in PLIKI:
        if isinstance(dane.get(n), dict):
            json.dump(dane[n], open(sciezka(n), "w"), ensure_ascii=False, indent=1)
            ok.append(n)
    return ok
