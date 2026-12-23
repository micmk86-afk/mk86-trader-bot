"""Pobiera z Eurostatu miesięczną sprzedaż detaliczną w Polsce (wolumen, bez wyrównania sezonowego) dla działów
handlu i zapisuje sklepy/sprzedaz_pl.json. Uruchamiane na GitHubie (workflow sklepy), bo tam Eurostat jest dostępny."""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_trtu_m"
ZAPYTANIA = ["?format=JSON&lang=EN&geo=PL&indic_bt=VOL_SLS&s_adj=NSA&unit=I21",
             "?format=JSON&lang=EN&geo=PL&s_adj=NSA&unit=I21",
             "?format=JSON&lang=EN&geo=PL&s_adj=NSA"]


def rozwin(js):
    """JSON-stat 2.0 → {(kod wymiaru, ...): wartość} plus etykiety."""
    ids, size = js["id"], js["size"]
    kody = []
    for d in ids:
        idx = js["dimension"][d]["category"]["index"]
        kody.append(sorted(idx, key=idx.get) if isinstance(idx, dict) else idx)
    out = {}
    for k, v in js["value"].items():
        k = int(k); pos = []
        for s in reversed(size):
            pos.append(k % s); k //= s
        pos.reverse()
        out[tuple(kody[i][p] for i, p in enumerate(pos))] = v
    return ids, out


def main():
    bledy = []
    for q in ZAPYTANIA:
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + q, headers={"User-Agent": "mk86-bot",
                                        "Accept": "application/json"}), timeout=60) as r:
                js = json.loads(r.read())
            ids, vals = rozwin(js)
            break
        except Exception as e:
            bledy.append("%s: %s" % (q, e))
    else:
        print("\n".join(bledy)); sys.exit(1)
    i_n, i_t = ids.index("nace_r2"), ids.index("time")
    other = [i for i, d in enumerate(ids) if d not in ("nace_r2", "time", "geo", "freq")]
    etyk = js["dimension"]["nace_r2"]["category"].get("label", {})
    seria = {}
    for k, v in vals.items():
        klucz = "|".join([k[i_n]] + [k[i] for i in other])
        seria.setdefault(klucz, {})[k[i_t]] = v
    out = {"zrodlo": BASE + q, "wymiary": ids, "etykiety": etyk,
           "serie": {k: dict(sorted(s.items())) for k, s in seria.items() if len(s) >= 36}}
    json.dump(out, open(os.path.join(HERE, "sprzedaz_pl.json"), "w"), ensure_ascii=False, indent=0)
    print("serii:", len(out["serie"]), "np.", sorted(out["serie"])[:12])


if __name__ == "__main__":
    main()
