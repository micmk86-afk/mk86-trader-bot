"""Plan 25/35/40 na 5 lat w widełkach, z poprawką na DZISIEJSZE warunki (25.12.2026).
Bierze losowane kawałki historii 2008–2025 (symulacja2.dane), zachowuje ich wahania i krachy, ale przesuwa średni
zwrot każdej części do założenia scenariusza (roczny zwrot w zł):
- historia: bez zmian;
- dziś (wycena): akcje 4,6% (drogi rynek USA: cena 1,72 × średnia 10 lat, piec_testow/WYNIKI.md, test D),
  euro-gotówka 2,0%, obligacje PL 5,0% (założenie przybliżone);
- zły: akcje 0%, gotówka 1,5%, obligacje 3,5%.
python3 ike_historia/symulacja3.py → ike_historia/symulacja3.txt"""
import importlib.util, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("s2", os.path.join(HERE, "symulacja2.py"))
s2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)
W = {"VWCE": .25, "TBSP": .35, "XEON": .40}
SCEN = [("historia 2008–2025", None), ("dziś (droga wycena)", {"VWCE": .046, "XEON": .020, "TBSP": .050}),
        ("zły", {"VWCE": .0, "XEON": .015, "TBSP": .035})]


def przesun(rows, cel):
    if not cel:
        return rows
    out = [dict(r) for r in rows]
    for k, roczny in cel.items():
        mu = st.fmean(math.log1p(r[k]) for r in rows)
        d = math.log1p(roczny) / 252 - mu
        for r in out:
            r[k] = math.expm1(math.log1p(r[k]) + d)
    return out


def main():
    rows = s2.dane()
    hist = {k: math.expm1(252 * st.fmean(math.log1p(r[k]) for r in rows)) for k in W}
    zl = lambda x: "{:,.0f} zł".format(x).replace(",", " ")
    L = ["Plan 25/35/40, 500 zł co miesiąc przez 5 lat (wpłaty 30 000 zł), %d ścieżek, po przewalutowaniu." % s2.SCIEZEK,
         "Historyczny średni zwrot w zł: akcje %.1f%%, obligacje %.1f%%, euro-gotówka %.1f%% rocznie." % tuple(100 * hist[k] for k in ("VWCE", "TBSP", "XEON")), ""]
    for nazwa, cel in SCEN:
        s = s2.symuluj(przesun(rows, cel), W)
        L.append("%-22s typowo %s, zły 1 na 10 %s, dobry 1 na 10 %s; spadek > 10%%: %.0f%% ścieżek" % (
            nazwa + ":", zl(s["mediana"]), zl(s["zly"]), zl(s["dobry"]), 100 * s["nad10"]))
    L += ["", "Wahania i krachy zostają z historii; zmienia się tylko średni zwrot. Założenia scenariuszy są przybliżone.",
          "Historia ani wycena nie gwarantują przyszłości."]
    open(os.path.join(HERE, "symulacja3.txt"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main()
