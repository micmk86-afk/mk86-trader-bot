"""Diagnostyka: która seria Eurostatu ma inflację w Polsce za 2026 (po zmianie klasyfikacji). Tylko wypisuje."""
import json, urllib.request

B = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"


def get(path):
    with urllib.request.urlopen(urllib.request.Request(B + path, headers={"User-Agent": "mk86-bot",
                                "Accept": "application/json"}), timeout=60) as r:
        return json.loads(r.read())


for ds in ("prc_hicp_manr", "prc_hicp_minr", "prc_hicp_midx", "prc_hicp_mmor", "prc_hicp_mv12r", "prc_hicp_cmon",
           "prc_hicp_mtot"):
    try:
        js = get(ds + "?format=JSON&lang=EN&geo=PL&lastTimePeriod=1")
        dims = {d: list(js["dimension"][d]["category"]["index"])[:12] for d in js["id"] if d not in ("geo", "freq")}
        print("ZBIÓR", ds, "ostatni okres:", list(js["dimension"]["time"]["category"]["index"]), "wymiary:", dims)
    except Exception as e:
        print("ZBIÓR", ds, "błąd:", type(e).__name__, str(e)[:100])
