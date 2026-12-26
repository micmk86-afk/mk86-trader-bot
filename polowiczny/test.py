"""Partial take-profit vs full exit, on the lab's own data and entries (rule: polowiczny/REGULA.md)."""
import datetime as dt, json, math, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import lab


def dwa(b, wejscia, m, od_ts, do_ts, a):
    out, zajete = [], {}
    for nazwa, i, k, wyjscie, maks in sorted(wejscia, key=lambda x: x[1]):
        if not (od_ts <= b[i][0] < do_ts) or zajete.get((nazwa, k), -1) >= i or not a[i]:
            continue
        e = b[i][4]; stop, cel, pol = e - k * m * a[i], e + k * 2 * m * a[i], e + k * m * a[i]
        A = B = None; bh = None; stopB = stop; j = i
        while j + 1 < len(b) and b[j + 1][0] < do_ts:
            j += 1
            h, l, cc = b[j][2], b[j][3], b[j][4]
            dol, gora = (l, h) if k == 1 else (h, l)
            koniec = (wyjscie and wyjscie(j)) or j - i >= maks
            if A is None:
                if (k == 1 and l <= stop) or (k == -1 and h >= stop): A = stop
                elif (k == 1 and h >= cel) or (k == -1 and l <= cel): A = cel
                elif koniec: A = cc
            if B is None:
                if (k == 1 and l <= stopB) or (k == -1 and h >= stopB):
                    B = stopB if bh is None else None; rest = stopB
                    if bh is not None: B = 0.5 * bh + 0.5 * rest
                elif bh is None and ((k == 1 and h >= pol) or (k == -1 and l <= pol)):
                    bh, stopB = pol, e
                    if (k == 1 and h >= cel) or (k == -1 and l <= cel): B = 0.5 * pol + 0.5 * cel
                elif bh is not None and ((k == 1 and h >= cel) or (k == -1 and l <= cel)):
                    B = 0.5 * bh + 0.5 * cel
                elif koniec:
                    B = cc if bh is None else 0.5 * bh + 0.5 * cc
            if A is not None and B is not None:
                break
        if A is None or B is None:
            continue
        zajete[(nazwa, k)] = j
        out.append((b[i][0], k * (A / e - 1), k * (B / e - 1)))
    return out


def main():
    dane = lab.wczytaj("730d", "5y")
    do = dt.datetime.now(lab.UTC).replace(hour=0, minute=0, second=0, microsecond=0); od = do - dt.timedelta(days=700)
    od_ts, do_ts = od.timestamp(), do.timestamp(); srodek = (od_ts + do_ts) / 2
    par = []
    for sym, (rynek, g, d) in dane.items():
        kos = 2 * lab.KOSZTY[rynek][0]
        for b, wej, m in ((g, lab.pomysly_godzinowe(g, rynek) if g else [], 1.5), (d, lab.pomysly_dzienne(d) if d else [], 2.0)):
            if b:
                par += [(t, x - kos, y - kos) for t, x, y in dwa(b, wej, m, od_ts, do_ts, lab.atr(b))]
    def stat(p):
        dl = [y - x for _, x, y in p]; sd = st.pstdev(dl) or 1e-9
        return {"transakcji": len(p), "A_srednio_proc": round(100 * st.fmean(x for _, x, _ in p), 4), "B_srednio_proc": round(100 * st.fmean(y for _, _, y in p), 4),
                "A_na_plus_proc": round(100 * sum(x > 0 for _, x, _ in p) / len(p), 1), "B_na_plus_proc": round(100 * sum(y > 0 for _, _, y in p) / len(p), 1),
                "t_parami": round(st.fmean(dl) / (sd / math.sqrt(len(dl))), 2)}
    w = {"razem": stat(par), "pierwsza_polowa": stat([p for p in par if p[0] < srodek]), "druga_polowa": stat([p for p in par if p[0] >= srodek])}
    w["zaliczony"] = w["razem"]["t_parami"] > 3.1 and all(w[h]["B_srednio_proc"] > w[h]["A_srednio_proc"] for h in ("pierwsza_polowa", "druga_polowa"))
    json.dump(w, open(os.path.join(HERE, "wynik.json"), "w"), indent=1); print(json.dumps(w))


if __name__ == "__main__":
    main()
