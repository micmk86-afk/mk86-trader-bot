"""Pobiera z Eurostatu inflację w Polsce (HICP): roczną zmianę cen miesiąc po miesiącu od 2000 r. i zapisuje
ike_historia/inflacja_pl.json (do symulacji obligacji EDO). Uruchamiane na GitHubie (workflow sklepy)."""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import ike

URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_manr"
       "?format=JSON&lang=EN&geo=PL&coicop=CP00&unit=RCH_A")


def main():
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "mk86-bot",
                                "Accept": "application/json"}), timeout=60) as r:
        rr = ike.parse_hicp(json.loads(r.read()))
    try:   # since 2026: the new data set with COICOP 2018 codes
        with urllib.request.urlopen(urllib.request.Request(URL.replace("prc_hicp_manr", "prc_hicp_minr").replace(
                "coicop=CP00", "coicop18=TOTAL"), headers={"User-Agent": "mk86-bot", "Accept": "application/json"}),
                timeout=60) as r:
            rr.update(ike.parse_hicp(json.loads(r.read())))
    except Exception as e:
        print("minr:", e)
    rr = {m: v for m, v in rr.items() if m >= "2000-01"}
    h = ike.hicp_pl()
    out = {"zrodlo": "Eurostat prc_hicp_manr (HICP Polska, zmiana rok do roku, %)", "rr": rr,
           "indeks_ostatni_miesiac": max(h) if h else None, "bledy_indeksu": ike.HICP_BLAD}
    json.dump(out, open(os.path.join(HERE, "ike_historia", "inflacja_pl.json"), "w"), indent=0)
    print("inflacja rr: %d miesięcy, ostatni %s = %s%%; indeks do %s %s" % (
        len(rr), max(rr), rr[max(rr)], out["indeks_ostatni_miesiac"], ike.HICP_BLAD))


if __name__ == "__main__":
    main()
