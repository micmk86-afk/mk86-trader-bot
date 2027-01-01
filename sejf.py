"""Point 3 (31.12.2026): a vault of untouched data. Information, not investment advice.

From now on new lab tests are built and tuned only on prices up to SEJF_OD. The vault (SEJF_OD onward) is opened once
per idea, for an idea that passed everything else, with its rule already committed; the opening is logged publicly in
lab/sejf.json and a second opening of the same idea is refused. 117 studies have already looked at all history, so the
vault is the only data they have not been fitted to.
    daty, ceny = sejf.przytnij(daty, ceny)              # building and tuning
    daty, ceny = sejf.otworz("nazwa", "plik/REGULA.md", daty, ceny)   # once, final check
"""
import datetime as dt
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SEJF_OD = dt.date(2024, 1, 1)        # three years 2024–2026 stay in the vault
DZIENNIK = os.path.join(HERE, "lab", "sejf.json")


def _dzien(x):
    if isinstance(x, dt.datetime):
        return x.date()
    if isinstance(x, dt.date):
        return x
    if isinstance(x, (int, float)):
        return dt.datetime.fromtimestamp(x, dt.timezone.utc).date()
    return dt.date.fromisoformat(str(x)[:10])


def przytnij(daty, *serie):
    """Keep only observations before the vault. Returns (daty, *serie)."""
    keep = [i for i, d in enumerate(daty) if _dzien(d) < SEJF_OD]
    out = [[daty[i] for i in keep]] + [[s[i] for i in keep] for s in serie]
    return tuple(out)


def otwarcia(plik=None):
    plik = plik or DZIENNIK
    return json.load(open(plik)) if os.path.exists(plik) else []


def otworz(pomysl, regula, daty, *serie, plik=None, dzis=None):
    """Only the vault part, once per idea. The rule file must exist (committed before opening)."""
    plik = plik or DZIENNIK
    if not os.path.exists(os.path.join(HERE, regula)) and not os.path.exists(regula):
        raise ValueError("sejf: najpierw zapisz regułę (%s), potem otwieraj" % regula)
    log = otwarcia(plik)
    if any(o["pomysl"] == pomysl for o in log):
        raise PermissionError("sejf: pomysł „%s” już raz sprawdzony na sejfie – drugi raz nie" % pomysl)
    log.append({"pomysl": pomysl, "regula": regula, "data": str(dzis or dt.date.today())})
    os.makedirs(os.path.dirname(plik), exist_ok=True)
    json.dump(log, open(plik, "w"), ensure_ascii=False, indent=1)
    keep = [i for i, d in enumerate(daty) if _dzien(d) >= SEJF_OD]
    return tuple([[daty[i] for i in keep]] + [[s[i] for i in keep] for s in serie])
