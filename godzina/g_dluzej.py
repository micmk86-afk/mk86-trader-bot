"""G: 2002-2026 stress history (rule: godzina/REGULA.md G). SPY and IEF in PLN at NBP USD/PLN, PLN cash at NBP rate - 0.3%."""
import importlib.util, json, os, statistics as st, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


wal = mod("wal", os.path.join(ROOT, "waluty_miesiace", "test.py"))
fk = mod("fk", os.path.join(HERE, "f_koszyk.py"))
pr = mod("pr", os.path.join(ROOT, "plan5", "prawdziwe.py"))


def main():
    usd = {dt.date.fromisoformat(k): v for k, v in wal.kursy("usd").items()}
    spy, ief = fk.dzienne("SPY"), fk.dzienne("IEF")
    dni = sorted(set(spy) & set(ief) & set(usd))
    rows = []
    for a, b in zip(dni, dni[1:]):
        rows.append({"d": b, "VWCE": spy[b] * usd[b] / (spy[a] * usd[a]) - 1, "TBSP": ief[b] * usd[b] / (ief[a] * usd[a]) - 1,
                     "XEON": (pr.stopa(b) - 0.3) / 100 / 252})
    OKNO, MIES = 1260, 21
    wyn = {"od": str(rows[0]["d"]), "do": str(rows[-1]["d"])}
    for akc in (0.20, 0.25, 0.30):
        w = {"VWCE": akc, "TBSP": (1 - akc) * 35 / 75, "XEON": (1 - akc) * 40 / 75}
        konce, spadki, starty = [], [], []
        for s in range(0, len(rows) - OKNO, MIES):
            wart, jedn, sz, dd = 0.0, 1.0, 1.0, 0.0
            for d in range(OKNO):
                if d % MIES == 0:
                    wart += 500
                ret = sum(w[k] * rows[s + d][k] for k in w)
                wart *= 1 + ret; jedn *= 1 + ret; sz = max(sz, jedn); dd = min(dd, jedn / sz - 1)
            konce.append(wart); spadki.append(dd); starty.append(str(rows[s]["d"])[:7])
        zle = [starty[i] for i, x in enumerate(spadki) if x < -0.10]
        wyn["%d" % round(100 * akc)] = {"okien": len(konce), "okien_ponad_10proc": round(100 * len(zle) / len(konce), 1),
                                         "najwiekszy_spadek_proc": round(100 * min(spadki), 1), "mediana_zl": round(st.median(konce)),
                                         "najgorszy_zl": round(min(konce)), "starty_okien_ponad_10proc": (zle[0] + "…" + zle[-1]) if zle else None}
        print(round(100 * akc), wyn["%d" % round(100 * akc)])
    json.dump(wyn, open(os.path.join(HERE, "g_wynik.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
