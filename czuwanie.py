"""1: watchdog. If the komendy job has not finished successfully for over 3 hours during the day (07–21 UTC),
send one warning a day: silence must never look like a working bot. Information, not investment advice."""
import datetime as dt, json, os, urllib.request

import notify

HERE = os.path.dirname(os.path.abspath(__file__))
STAN = os.path.join(HERE, "status", "czuwanie.txt")
PROG = dt.timedelta(hours=3)


def ostatni_sukces():
    """Time of the newest successful komendy run (public GitHub API of this public repository), or None."""
    repo = os.environ.get("GITHUB_REPOSITORY", "micmk86-afk/mk86-trader-bot")
    req = urllib.request.Request("https://api.github.com/repos/%s/actions/workflows/komendy.yml/runs?status=success&per_page=1" % repo,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "mk86-bot"})
    runs = json.loads(urllib.request.urlopen(req, timeout=30).read()).get("workflow_runs") or []
    return dt.datetime.fromisoformat(runs[0]["updated_at"].replace("Z", "+00:00")) if runs else None


def sprawdz(teraz=None, ostatni=None):
    teraz = teraz or dt.datetime.now(dt.timezone.utc)
    if not 7 <= teraz.hour <= 21:
        return False
    ostatni = ostatni if ostatni is not None else ostatni_sukces()
    dzis = teraz.date().isoformat()
    if not ostatni or teraz - ostatni <= PROG or (os.path.exists(STAN) and open(STAN).read().strip() == dzis):
        return False
    os.makedirs(os.path.dirname(STAN), exist_ok=True)
    open(STAN, "w").write(dzis)
    godz = int((teraz - ostatni).total_seconds() // 3600)
    notify.send("⚠️ <b>Bot się spóźnia</b>: odpowiedzi na komendy nie działały od ok. %d h (GitHub wstrzymuje harmonogram). "
                "Wiadomości przyjdą z opóźnieniem; nic nie ginie, IKE bez zmian. Sprawdzę to." % godz, html=True)
    return True


if __name__ == "__main__":
    try:
        sprawdz()
    except Exception as e:   # the watchdog must never break the evening card
        print("czuwanie:", type(e).__name__)
