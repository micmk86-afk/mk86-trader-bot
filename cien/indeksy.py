"""ORB in the shadow on the indices you can trade in XTB: DE40 (DAX) and US500 (ideas 1.1 and 1.2; rule:
cien/REGULA.md, addendum 24.12.2026). Runs after the US close, stores each day once in cien/indeksy.json.
python3 cien/indeksy.py [--druk]
"""
import datetime as dt, json, os, statistics as st, sys, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(HERE, "indeksy.json")
OD = dt.date(2026, 12, 28)
KOSZT = 0.00005   # XTB CFD spread a side: about 1 point on DE40, 0.5 on US500
RYNKI = {
    "DE40": {"sym": "^GDAXI", "tz": "Europe/Berlin", "start": dt.time(9, 0), "ostatnie": dt.time(16, 0), "flat": dt.time(17, 25)},
    "US500": {"sym": "^GSPC", "tz": "America/New_York", "start": dt.time(9, 30), "ostatnie": dt.time(15, 30), "flat": dt.time(15, 55)},
}


def swiece(sym, tz):
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=5d&interval=5m" % sym
    d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}),
                                          timeout=30).read())["chart"]["result"][0]
    q = d["indicators"]["quote"][0]
    dni = {}
    for j, t in enumerate(d["timestamp"]):
        o, h, l, c = q["open"][j], q["high"][j], q["low"][j], q["close"][j]
        if None in (o, h, l, c):
            continue
        czas = dt.datetime.fromtimestamp(t, ZoneInfo(tz))
        dni.setdefault(czas.date(), []).append((czas, o, h, l, c))
    return dni


def orb(bs, r):
    """Long only: 15-minute range, entry on a 5-minute close above it, stop at the middle, target 2R, flat at the end."""
    bs = [b for b in bs if b[0].time() >= r["start"]]
    if len(bs) < 6:
        return None
    hi, lo = max(b[2] for b in bs[:3]), min(b[3] for b in bs[:3])
    for i in range(3, len(bs)):
        if (bs[i][0] + dt.timedelta(minutes=5)).time() > r["ostatnie"]:
            return None
        if bs[i][4] > hi:
            e = bs[i][4]; s = (hi + lo) / 2; ryz = e - s
            if ryz <= 0:
                return None
            cel = e + 2 * ryz
            px = bs[-1][4]
            for b in bs[i + 1:]:
                if b[0].time() >= r["flat"]:
                    px = b[1]; break
                if b[3] <= s:
                    px = min(b[1], s); break
                if b[2] >= cel:
                    px = max(b[1], cel) if b[1] >= cel else cel; break
            return {"czas": bs[i][0].strftime("%H:%M"), "R": round((px * (1 - KOSZT) - e * (1 + KOSZT)) / ryz, 4)}
    return None


def aktualizuj():
    w = json.load(open(PLIK)) if os.path.exists(PLIK) else {"od": str(OD), "dni": {}}
    for nazwa, r in RYNKI.items():
        try:
            dni = swiece(r["sym"], r["tz"])
        except Exception as e:
            print("%s: %s" % (nazwa, e)); continue
        for d, bs in dni.items():
            klucz = "%s %s" % (nazwa, d)
            if d < OD or klucz in w["dni"] or d >= dt.datetime.now(ZoneInfo(r["tz"])).date() and \
                    dt.datetime.now(ZoneInfo(r["tz"])).time() < r["flat"]:
                continue
            w["dni"][klucz] = orb(bs, r) or {"brak": True}
    json.dump(w, open(PLIK, "w"), indent=1)
    return w


def raport(w):
    L = ["📈 <b>ORB na indeksach XTB</b> (w cieniu od %s)" % dt.date.fromisoformat(w["od"]).strftime("%d.%m")]
    for nazwa in RYNKI:
        rs = [v["R"] for k, v in w["dni"].items() if k.startswith(nazwa) and "R" in v]
        sesji = sum(1 for k in w["dni"] if k.startswith(nazwa))
        L.append("• %s: %d sesji, %d transakcji%s" % (nazwa, sesji, len(rs), (", średnio %+.3fR" % st.fmean(rs)).replace(".", ",")
                                                       if rs else ""))
    L.append("<i>Ocena po 60 sesjach na każdym indeksie; wcześniej to głównie przypadek.</i>")
    return "\n".join(L)


if __name__ == "__main__":
    w = aktualizuj()
    if "--druk" in sys.argv:
        print(raport(w))
