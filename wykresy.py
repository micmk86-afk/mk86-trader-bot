"""Tygodniowy wykres na Telegram (pomysł 1): krzywa wyniku bota na papierze z obsunięciem i portfel IKE/IKZE.

python3 wykresy.py           tworzy status/wykres.png i wysyła go na grupę
python3 wykresy.py --druk    tylko tworzy plik
"""
import datetime as dt, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "status", "wykres.png")


def krzywa(closed, fees=None):
    """Cumulative net USD per trading day after costs (and after the XTB commission if fees given): [(date, usd)]."""
    import paper
    days = {}
    for t in sorted(closed, key=lambda t: (t["date"], t.get("time", ""))):
        net = t["usd"] - (t["entry"] + t["exit"]) * paper.COST_SIDE * t["shares"] - (fees or {}).get(id(t), 0)
        days[t["date"]] = days.get(t["date"], 0) + net
    out, cum = [], 0.0
    for d in sorted(days):
        cum += days[d]
        out.append((dt.date.fromisoformat(d), cum))
    return out


KAPITAL = 5000.0


def spy_krzywa(dni, kapital=KAPITAL, closes=None):
    """Idea: the bot against simply holding the S&P 500. Gain in USD of `kapital` bought in SPY at the close of the
    session before the bot's first trading day, valued at each day's close: [(date, usd)]."""
    if not dni:
        return []
    if closes is None:
        import time, urllib.request
        p1 = int(time.mktime((dni[0] - dt.timedelta(days=10)).timetuple()))
        url = ("https://query1.finance.yahoo.com/v8/finance/chart/SPY?period1=%d&period2=%d&interval=1d"
               % (p1, time.time() + 86400))
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                                  timeout=20).read())["chart"]["result"][0]
            closes = {dt.datetime.fromtimestamp(t + 21600, dt.timezone.utc).date(): c
                      for t, c in zip(d["timestamp"], d["indicators"]["adjclose"][0]["adjclose"]) if c}
        except Exception:
            return []
    przed = [d for d in closes if d < dni[0]]
    if not przed:
        return []
    c0 = closes[max(przed)]
    out = []
    for d in dni:
        znane = [x for x in closes if x <= d]
        if znane:
            out.append((d, kapital * (closes[max(znane)] / c0 - 1)))
    return out


def obsuniecie(curve):
    peak, worst = 0.0, 0.0
    for _, v in curve:
        peak = max(peak, v)
        worst = min(worst, v - peak)
    return worst


def rysuj(path=OUT):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import paper, ike
    led = paper.load_ledger()
    cl = [t for t in led["orb"]["closed"] if t.get("exit") is not None]
    fees, _ = paper.xtb_prowizje(cl)
    a, b = krzywa(cl), krzywa(cl, fees)
    hist = ike.wczytaj()["stan"].get("historia", [])
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7.5), dpi=110)
    if a:
        ax1.plot([d for d, _ in a], [v for _, v in a], "-o", color="#1f77b4", label="po kosztach 0,02%")
        ax1.plot([d for d, _ in b], [v for _, v in b], "-o", color="#d62728", label="z prowizją XTB ponad limit")
        spy = spy_krzywa([d for d, _ in a])
        if spy:
            ax1.plot([d for d, _ in spy], [v for _, v in spy], "--", color="#7f7f7f",
                     label="5 000 USD w S&P 500 (SPY)")
        ax1.axhline(0, color="grey", lw=0.8)
        ax1.fill_between([d for d, _ in a], [v for _, v in a], 0, where=[v < 0 for _, v in a], interpolate=True,
                         color="#d62728", alpha=0.08)
        ax1.legend(loc="best", fontsize=8)
    else:
        ax1.text(0.5, 0.5, "jeszcze brak zamkniętych transakcji", ha="center", transform=ax1.transAxes)
    ax1.set_title("Bot ORB na papierze: wynik narastająco (USD)  |  obsunięcie %.0f USD" % obsuniecie(a or [(0, 0)]))
    ax1.grid(alpha=0.3)
    if hist:
        ax2.plot([dt.date.fromisoformat(h[0]) for h in hist], [h[1] for h in hist], color="#2ca02c", label="wartość")
        ax2.step([dt.date.fromisoformat(h[0]) for h in hist], [h[2] for h in hist], where="post", color="grey",
                 ls="--", label="wpłaty")
        ax2.legend(loc="best", fontsize=8)
    else:
        ax2.text(0.5, 0.5, "IKE/IKZE: pierwsza wpłata 11.01.2027", ha="center", transform=ax2.transAxes)
        ax2.set_xticks([]); ax2.set_yticks([])
    ax2.set_title("Portfel IKE/IKZE (zł)")
    ax2.grid(alpha=0.3)
    import matplotlib.dates as mdates
    for ax in (ax1, ax2):
        if ax.get_xticks().size and ax.lines:
            xs = sorted({x for ln in ax.lines for x in ln.get_xdata() if isinstance(x, dt.date)})
            if len(xs) <= 12:
                ax.set_xticks(xs)                       # one label per trading day, never several on one day
            else:
                ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=4, maxticks=10))
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
            ax.tick_params(axis="x", labelrotation=30)
    fig.tight_layout()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path)
    plt.close(fig)
    return path, a, b, (spy if a else [])


if __name__ == "__main__":
    p, a, b = rysuj()
    print("wykres:", p)
    if "--druk" not in sys.argv:
        import notify
        cap = "📈 <b>Wykres tygodnia</b>"
        if a:
            cap += "\nBot ORB (papier): %+.0f USD po kosztach, %+.0f USD z prowizją XTB" % (a[-1][1], b[-1][1])
        notify.telegram_file(p, cap)
