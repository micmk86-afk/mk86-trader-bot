"""Test bez błędu przeżywalności (reguła: przezywalnosc/REGULA.md). python3 przezywalnosc/test.py → wynik.txt"""
import concurrent.futures as cf, csv, datetime as dt, importlib.util, os, statistics as st, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sk", os.path.join(os.path.dirname(HERE), "skaner", "test.py"))
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
DZIEN = "2016-12-30"


def sklad(dzien=DZIEN):
    wiersz = None
    for r in csv.DictReader(open(os.path.join(HERE, "sklad.csv"))):
        if r["date"] <= dzien:
            wiersz = r
    return sorted(wiersz["tickers"].split(","))


def zwrot(rows, od="2017-01-03"):
    rr = [r for r in rows if r[0] >= od]
    return rr[-1][2] / rr[0][2] - 1 if len(rr) > 2000 else None


def s3(rows, spy, od_oceny="2021"):
    out = []
    for i in sk.sygnaly(rows)["S3"]:
        if rows[i][0][:4] < od_oceny or i + 21 >= len(rows):
            continue
        a, b = rows[i + 1], rows[i + 20]
        if a[0] not in spy or b[0] not in spy:
            continue
        r = b[2] / a[1] - 1 - (spy[b[0]][2] / spy[a[0]][1] - 1) - sk.KOSZT
        out.append((a[0][:7], r))
    return out


def main():
    b = sklad()
    a = sk.LISTA_BOTA + sk.SP500
    spy = {r[0]: r for r in sk.dane("SPY")}
    with cf.ThreadPoolExecutor(8) as ex:
        dane = dict(zip(sorted(set(a) | set(b)), ex.map(lambda s: sk.dane(s.replace(".", "-")), sorted(set(a) | set(b)))))
    brak = [s for s in b if len(dane[s]) < 600]
    za = [x for x in (zwrot(dane[s]) for s in a) if x is not None]
    zb = [x for x in (zwrot(dane[s]) for s in b) if x is not None]
    syg = [x for s in b if s not in brak for x in s3(dane[s], spy)]
    m = st.fmean(r for _, r in syg); lo, hi = sk.boot(syg)
    p = lambda x: "%+.1f%%" % (100 * x)
    L = ["Grupa B: %d spółek w S&P 500 na %s; bez danych w Yahoo (wycofane, przejęte): %d (%.0f%%)" % (
            len(b), DZIEN, len(brak), 100 * len(brak) / len(b)),
         "P1: średni zwrot 2017–2026, grupa A (dzisiejsze duże spółki, %d): %s; grupa B (%d z danymi): %s; "
         "mediana A %s, B %s" % (len(za), p(st.fmean(za)), len(zb), p(st.fmean(zb)), p(st.median(za)), p(st.median(zb))),
         "P2: RSI<30 na grupie B od 2021: %d sygnałów, średnio %s po kosztach ponad SPY [95%%: %s; %s] → %s" % (
            len(syg), "%+.2f%%" % (100 * m), "%+.2f%%" % (100 * lo), "%+.2f%%" % (100 * hi),
            "ZALICZONA" if m > 0 and lo > 0 else "NIEZALICZONA")]
    open(os.path.join(HERE, "wynik.txt"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
