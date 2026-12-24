"""3.5: weekly archive of daily GPW prices (spółki z raporty/test.py and dywidendy.py), so that companies which leave
the exchange later stay in our data and future GPW tests have no survivorship bias. data-gpw/<TICKER>.json.gz
python3 gpw_archiwum.py
"""
import gzip, importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "data-gpw")


def spolki():
    spec = importlib.util.spec_from_file_location("rap", os.path.join(HERE, "raporty", "test.py"))
    rap = importlib.util.module_from_spec(spec); spec.loader.exec_module(rap)
    import dywidendy
    return rap, sorted(set(rap.SPOLKI) | set(dywidendy.SPOLKI))


def main():
    rap, lista = spolki()
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for s in lista:
        p = os.path.join(OUT, s + ".json.gz")
        stare = json.load(gzip.open(p)) if os.path.exists(p) else {}
        nowe = rap.dzienne(s) or {}
        if nowe:
            stare.update(nowe)   # keep every day ever seen, even if the source later drops the company
            json.dump(stare, gzip.open(p, "wt"))
            n += 1
    print("GPW: zapisane %d z %d spółek" % (n, len(lista)))


if __name__ == "__main__":
    main()
