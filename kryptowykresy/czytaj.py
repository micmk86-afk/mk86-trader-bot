"""Reading crypto charts step by step (trend, candles, support/resistance, volume, RSI) on real Yahoo data,
10 coins, one documented chart each, plus an honest check of how often the same reading was right in the past."""
import datetime as dt, json, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "youtube"))
import importlib.util
s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(HERE), "youtube", "test.py")); yt = importlib.util.module_from_spec(s); s.loader.exec_module(yt)
import json as _j, urllib.request, time
MONETY = ["BTC-USD", "ETH-USD", "SOL-USD", "XRP-USD", "BNB-USD", "ADA-USD", "DOGE-USD", "LINK-USD", "AVAX-USD", "DOT-USD"]


def dane(sym):
    """Daily OHLCV (Yahoo)."""
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%s?range=10y&interval=1d" % sym
    r = _j.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]; out = []
    for t, o, h, l, c, v in zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"], q["volume"]):
        if None not in (o, h, l, c, v):
            out.append((dt.datetime.utcfromtimestamp(t).date(), o, h, l, c, v))
    time.sleep(0.3)
    return out[:-1] if out and out[-1][0] >= dt.datetime.utcnow().date() else out   # only finished days


def sma(c, n, i):
    return sum(c[i - n + 1:i + 1]) / n if i >= n - 1 else None


def rsi14(c):
    R = yt.rsi(c, 14); return R


def pivoty(rows, i, okno=90, k=5):
    """Swing highs/lows (local extremes over +-k days) in the last `okno` days before i."""
    hi, lo = [], []
    for j in range(max(k, i - okno), i - k + 1):
        if rows[j][2] == max(r[2] for r in rows[j - k:j + k + 1]):
            hi.append(rows[j][2])
        if rows[j][3] == min(r[3] for r in rows[j - k:j + k + 1]):
            lo.append(rows[j][3])
    return hi, lo


def odczyt(rows, i, R):
    c = [r[4] for r in rows]; x = c[i]; s50, s200 = sma(c, 50, i), sma(c, 200, i)
    hi, lo = pivoty(rows, i)
    # 1 trend: averages + structure of the last two swings
    struk = "brak"
    if len(hi) >= 2 and len(lo) >= 2:
        if hi[-1] > hi[-2] and lo[-1] > lo[-2]:
            struk = "wyższe szczyty i dołki"
        elif hi[-1] < hi[-2] and lo[-1] < lo[-2]:
            struk = "niższe szczyty i dołki"
        else:
            struk = "mieszane"
    if s200 and x > s50 > s200:
        trend = "wzrostowy"
    elif s200 and x < s50 < s200:
        trend = "spadkowy"
    else:
        trend = "boczny"
    # 2 support / resistance: nearest swing low below, swing high above
    wsp = max([v for v in lo if v < x], default=None); opor = min([v for v in hi if v > x], default=None)
    # 3 volume
    v5 = st.fmean(r[5] for r in rows[i - 4:i + 1]); v50 = st.fmean(r[5] for r in rows[i - 49:i + 1])
    # 4 last candle
    _, o, h, l, cl, _ = rows[i]; zakres = max(h - l, 1e-12); korpus = abs(cl - o)
    dolny, gorny = min(o, cl) - l, h - max(o, cl)
    if dolny > 2 * korpus and dolny > 0.5 * zakres:
        swieca = "długi dolny knot (odrzucenie niższych cen)"
    elif gorny > 2 * korpus and gorny > 0.5 * zakres:
        swieca = "długi górny knot (odrzucenie wyższych cen)"
    elif korpus > 0.6 * zakres:
        swieca = "duży korpus %s" % ("wzrostowy" if cl > o else "spadkowy")
    else:
        swieca = "niezdecydowana (mały korpus)"
    return {"data": rows[i][0].isoformat(), "cena": x, "trend": trend, "struktura": struk, "sma50": s50, "sma200": s200, "wsparcie": wsp, "opor": opor,
            "wolumen_x": v5 / v50 if v50 else None, "swieca": swieca, "rsi": R[i]}


def historia(rows, R, dni=30):
    """How often did price rise over the next `dni` days, by trend label (all past days)."""
    c = [r[4] for r in rows]; wyn = {"wzrostowy": [], "spadkowy": [], "boczny": [], "wszystkie": []}
    for i in range(200, len(rows) - dni):
        s50, s200 = sma(c, 50, i), sma(c, 200, i); x = c[i]
        t = "wzrostowy" if x > s50 > s200 else "spadkowy" if x < s50 < s200 else "boczny"
        up = c[i + dni] > x; wyn[t].append(up); wyn["wszystkie"].append(up)
    return {k: (round(100 * sum(v) / len(v)), len(v)) for k, v in wyn.items() if v}


def rysuj(sym, rows, i, o, plik):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    a = max(0, i - 119); seg = rows[a:i + 1]; c = [r[4] for r in rows]
    fig, (ax, av) = plt.subplots(2, 1, figsize=(10, 5.6), dpi=110, sharex=True, gridspec_kw={"height_ratios": [3.2, 1]})
    for k, (_, op, h, l, cl, v) in enumerate(seg):
        kol = "#1a9850" if cl >= op else "#d73027"
        ax.vlines(k, l, h, color=kol, lw=0.8); ax.add_patch(plt.Rectangle((k - 0.35, min(op, cl)), 0.7, max(abs(cl - op), 1e-12), color=kol))
        av.bar(k, v, color=kol, width=0.7)
    for n, kol in ((50, "#e0a000"), (200, "#5050c0")):
        y = [sma(c, n, a + k) for k in range(len(seg))]
        ax.plot(range(len(seg)), y, color=kol, lw=1.3, label="średnia %d dni" % n)
    if o["wsparcie"]:
        ax.axhline(o["wsparcie"], color="#1a9850", ls="--", lw=1, label="wsparcie " + fmt(o["wsparcie"]))
    if o["opor"]:
        ax.axhline(o["opor"], color="#d73027", ls="--", lw=1, label="opór " + fmt(o["opor"]))
    ax.set_title("%s – ostatnie 120 dni do %s (świece dzienne)" % (sym.replace("-USD", "/USD"), o["data"]), fontsize=11)
    ax.legend(fontsize=7, loc="upper left"); ax.grid(alpha=0.25); av.set_ylabel("wolumen", fontsize=8); av.grid(alpha=0.25)
    tk = list(range(0, len(seg), 20)); av.set_xticks(tk); av.set_xticklabels([seg[k][0].strftime("%d.%m") for k in tk], fontsize=8)
    fig.tight_layout(); fig.savefig(plik); plt.close(fig)


def fmt(x):
    if x is None:
        return "–"
    return ("{:,.0f}".format(x).replace(",", " ") if x >= 100 else "%.4g" % x)


def html(lin):
    """One self-contained page (charts embedded) for the phone."""
    import base64, re
    out = ['<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>Jak czytać wykresy – kryptowaluty</title><style>body{font-family:system-ui,sans-serif;max-width:900px;margin:auto;padding:12px;line-height:1.45}'
           'img{width:100%}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border:1px solid #ccc;padding:4px 6px;text-align:left}</style></head><body>']
    tab = False
    for l in lin:
        l2 = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", l)
        if l.startswith("|"):
            if set(l.replace("|", "").strip()) <= set("-"):
                continue
            cells = [c.strip() for c in l2.strip("|").split("|")]
            if not tab:
                out.append("<table>"); tab = True
            out.append("<tr>" + "".join("<td>%s</td>" % c for c in cells) + "</tr>"); continue
        if tab:
            out.append("</table>"); tab = False
        m = re.match(r"!\[\]\((.+)\)", l)
        if m:
            b = base64.b64encode(open(os.path.join(HERE, m.group(1)), "rb").read()).decode()
            out.append('<img alt="wykres" src="data:image/png;base64,%s">' % b)
        elif l.startswith("## "):
            out.append("<h2>%s</h2>" % l2[3:])
        elif l.startswith("# "):
            out.append("<h1>%s</h1>" % l2[2:])
        elif l.strip():
            out.append("<p>%s</p>" % l2)
    if tab:
        out.append("</table>")
    open(os.path.join(HERE, "RAPORT.html"), "w").write("\n".join(out) + "</body></html>")


if __name__ == "__main__":
    lin = ["# Jak czytać wykresy – 10 przykładów na prawdziwych kryptowalutach (%s)" % dt.date.today().isoformat(), "",
           "Metoda w 5 krokach (jak w poradnikach SII, XTB, mBanku): **1. trend** (średnie 50 i 200 dni + układ szczytów i dołków), "
           "**2. wsparcie i opór** (ostatnie dołki i szczyty z 90 dni), **3. wolumen** (5 dni wobec 50 dni), **4. ostatnia świeca**, **5. RSI(14)** "
           "(poniżej 30 – mocno wyprzedane, powyżej 70 – mocno wykupione).",
           "Pod każdym odczytem: **sprawdzian na historii tej monety** – jak często cena była wyżej po 30 dniach, gdy wykres wyglądał tak samo, "
           "wobec dowolnego dnia. To pokazuje, ile odczyt naprawdę jest wart. Dane: Yahoo Finance, świece dzienne, tylko zakończone dni.", ""]
    zb = []
    for n_, sym in enumerate(MONETY, 1):
        try:
            rows = dane(sym)
        except Exception as e:
            lin += ["## %d. %s – brak danych (%s)" % (n_, sym, type(e).__name__), ""]; continue
        if len(rows) < 260:
            continue
        R = rsi14([r[4] for r in rows]); i = len(rows) - 1; o = odczyt(rows, i, R); h = historia(rows, R)
        plik = "wykres_%s.png" % sym.split("-")[0].lower(); rysuj(sym, rows, i, o, os.path.join(HERE, plik))
        r30 = rows[i - 30][4]; zmiana30 = 100 * (o["cena"] / r30 - 1)
        wol = o["wolumen_x"]; wol_t = "wyższy niż zwykle" if wol and wol > 1.3 else "niższy niż zwykle" if wol and wol < 0.7 else "przeciętny"
        rsi_t = "wyprzedane" if o["rsi"] < 30 else "wykupione" if o["rsi"] > 70 else "neutralne"
        ht, hw = h.get(o["trend"], (None, 0)), h["wszystkie"]
        lin += ["## %d. %s" % (n_, sym.replace("-USD", "/USD")), "", "![](%s)" % plik, "",
                "| krok | odczyt |", "|---|---|",
                "| cena (%s) | %s USD, %+.1f%% w 30 dni |" % (o["data"], fmt(o["cena"]), zmiana30),
                "| 1. trend | **%s** (średnia 50: %s, średnia 200: %s); układ: %s |" % (o["trend"], fmt(o["sma50"]), fmt(o["sma200"]), o["struktura"]),
                "| 2. wsparcie / opór | %s / %s USD |" % (fmt(o["wsparcie"]), fmt(o["opor"])),
                "| 3. wolumen | %s (%.1f× średniej z 50 dni) |" % (wol_t, wol or 0),
                "| 4. ostatnia świeca | %s |" % o["swieca"],
                "| 5. RSI(14) | %.0f – %s |" % (o["rsi"], rsi_t),
                "| **sprawdzian na historii** | przy trendzie „%s” cena była wyżej po 30 dniach w **%s%%** przypadków (%d dni); w dowolnym dniu: %s%% |" % (
                    o["trend"], ht[0], ht[1], hw[0]), ""]
        zb.append({"moneta": sym, "trend": o["trend"], "rsi": round(o["rsi"]), "hist_trend_proc": ht[0], "hist_dowolny_proc": hw[0], "dni": ht[1]})
    lin += ["## Podsumowanie", "", "| moneta | trend dziś | RSI | wyżej po 30 dniach przy takim trendzie | w dowolnym dniu |", "|---|---|---|---|---|"]
    lin += ["| %s | %s | %d | %s%% | %s%% |" % (z["moneta"], z["trend"], z["rsi"], z["hist_trend_proc"], z["hist_dowolny_proc"]) for z in zb]
    roz = [z["hist_trend_proc"] - z["hist_dowolny_proc"] for z in zb if z["hist_trend_proc"] is not None]
    lin += ["", "**Uczciwy wniosek:** odczyt wykresu zmienia szansę wzrostu w ciągu 30 dni średnio o %+.0f pkt proc. względem dowolnego dnia "
            "(od %+d do %+d pkt). Wykres porządkuje decyzje i pomaga ustawić stop pod wsparciem, ale nie mówi, co się stanie – "
            "to zgodne z naszymi testami (prognozy/WYNIKI.md, odczyt_wykresow). To nie jest porada inwestycyjna." % (
                st.fmean(roz), min(roz), max(roz)) if roz else ""]
    open(os.path.join(HERE, "RAPORT.md"), "w").write("\n".join(lin) + "\n")
    json.dump(zb, open(os.path.join(HERE, "wynik.json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join(lin[-14:]))
    html(lin)

