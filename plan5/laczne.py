"""Combined plan calculations (rule: plan5/REGULA_LACZNE.md). Measures only; the IKE split is not changed."""
import importlib.util, json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("p5", os.path.join(HERE, "test.py")); p5 = importlib.util.module_from_spec(s); s.loader.exec_module(p5)
p6, s2 = p5.p6, p5.s2


def zlote(rows, przesun=0.0):
    out = []
    for r in rows:
        out.append(dict(r, XEON=(p5.NBP[r["d"].year] + przesun - 0.3) / 100 / 252))
    return out


def okna_wplaty(rows):
    w = [p5.okno_wplaty(rows, s) for s in range(0, len(rows) - p6.OKNO, p6.MIES)]
    k = [x[0] for x in w]
    return {"mediana_zl": round(st.median(k)), "najgorszy_zl": round(min(k)),
            "okien_ze_spadkiem_ponad_10proc": round(100 * sum(x[1] < -0.10 for x in w) / len(w), 1),
            "najwiekszy_spadek_proc": round(100 * min(x[1] for x in w), 1)}


def rok(rows, y):
    r = [x for x in rows if x["d"].year == y]
    wart = {k: 30000 * w for k, w in p5.W.items()}
    sz, dd, n = 30000.0, 0.0, 0
    for x in r:
        if n % 21 == 0:
            suma = sum(wart.values()); wart = {k: suma * w for k, w in p5.W.items()}
        n += 1
        for k in wart:
            wart[k] *= 1 + x[k]
        v = sum(wart.values()); sz = max(sz, v); dd = min(dd, v / sz - 1)
    return {"koniec_zl": round(sum(wart.values())), "najwiekszy_spadek_proc": round(100 * dd, 1)}


def ike_ikze(r, stawka, lata=30, rocznie=6000.0):
    out = {}
    for nazwa, udzial in (("calosc_IKE", 0.0), ("polowa_IKZE", 0.5), ("calosc_IKZE", 1.0)):
        ike = ikze = 0.0; zwrot = 0.0
        for _ in range(lata):
            ike = (ike + rocznie * (1 - udzial) + zwrot) * (1 + r)
            ikze = (ikze + rocznie * udzial) * (1 + r)
            zwrot = rocznie * udzial * stawka          # PIT refund, paid into IKE next year
        out[nazwa] = round(ike + ikze * 0.9)
    return out


def main():
    rows = s2.dane()
    z = zlote(rows)
    wyn = {"1_okna_5_lat": {"obecny_plan_wyrownywanie": p6.opis_okien(rows)[0], "obecny_plan_wplaty_do_brakujacej": okna_wplaty(rows),
                             "nowy_gotowka_zl": okna_wplaty(z), "nowy_stopy_minus_1pkt": okna_wplaty(zlote(rows, -1)),
                             "nowy_stopy_plus_1pkt": okna_wplaty(zlote(rows, 1))},
           "2_lata_kryzysu": {str(y): {"obecny": rok(rows, y), "nowy": rok(z, y)} for y in (2008, 2011, 2015, 2018, 2020, 2022)},
           "3_trzydziesci_lat_gotowka_zl": p5.e_sciezki(z),
           "4_IKE_IKZE_6000_rocznie_30_lat": {"zwrot_%.1f_stawka_%d" % (100 * r, round(100 * t)): ike_ikze(r, t) for r in (0.044, 0.07) for t in (0.12, 0.32)}}
    json.dump(wyn, open(os.path.join(HERE, "laczne.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in wyn.items():
        print(k, json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
