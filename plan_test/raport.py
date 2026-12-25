"""HTML page from plan_test/wynik.json (python3 plan_test/raport.py)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
pl = lambda x: ("%+.1f%%" % x).replace(".", ",")
zl = lambda x: "{:,.0f} zł".format(x).replace(",", " ")


def html(w):
    L, W = w["lata"], w["warianty"]
    lata = sorted(L["plan"], key=int)
    kol = {"plan": "#1565c0", "akcje": "#ef6c00", "gotowka": "#9e9e9e"}
    nm = {"plan": "Twój plan IKE", "akcje": "Same akcje", "gotowka": "Sama euro-gotówka"}
    sz, h0, sk = 46, 170, 4.5   # bar group width, zero line, px per %
    svg = ['<svg viewBox="0 0 %d 245" width="100%%" role="img" aria-label="Wynik każdego roku">' % (60 + sz * len(lata))]
    for v in (-10, 0, 10, 20, 30):
        y = h0 - v * sk
        svg.append('<line x1="50" x2="%d" y1="%.0f" y2="%.0f" stroke="%s"/><text x="44" y="%.0f" text-anchor="end" font-size="11" fill="#666">%+d%%</text>'
                   % (60 + sz * len(lata), y, y, "#999" if v == 0 else "#eee", y + 4, v))
    for i, r in enumerate(lata):
        x0 = 58 + i * sz
        for j, k in enumerate(("plan", "akcje", "gotowka")):
            v = L[k][r]; y = h0 - max(v, 0) * sk; hh = abs(v) * sk
            svg.append('<rect x="%d" y="%.1f" width="12" height="%.1f" rx="2" fill="%s"><title>%s %s: %s</title></rect>' % (x0 + j * 13, y, max(hh, 1), kol[k], r, nm[k], pl(v)))
        svg.append('<text x="%d" y="236" font-size="11" text-anchor="middle" fill="#444">%s</text>' % (x0 + 19, r))
    svg.append("</svg>")
    wiersze = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td><b>%s</b></td><td>%s</td></tr>" % (
        v["nazwa"], zl(v["wplacone"]), zl(v["wartosc"]), zl(v["zysk"]), pl(v["spadek"])) for v in W.values())
    o5 = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%d%%</td><td>%d%%</td></tr>" % (
        W[k]["nazwa"], pl(o["sredni_zysk_proc"]), pl(o["najgorszy_proc"]), pl(o["najlepszy_proc"]), o["na_minusie_proc"], o["spadek_ponad_10_proc"])
        for k, o in w["okna5"].items())
    rok = "".join("<tr><td>%s</td>%s</tr>" % (r, "".join('<td style="color:%s">%s</td>' % ("#c62828" if L[k][r] < 0 else "#2e7d32", pl(L[k][r]))
                  for k in ("plan", "rok", "panika", "akcje", "gotowka"))) for r in lata)
    rp = w["realnie_plan"]
    return """<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>Test planu IKE na historii 2008–2026</title>
<style>body{font-family:system-ui,sans-serif;margin:24px auto;max-width:980px;color:#222;padding:0 12px}table{border-collapse:collapse;margin:8px 0 20px;font-size:14px;width:100%%}
td,th{border-bottom:1px solid #e5e5e5;padding:6px 8px;text-align:right}td:first-child,th:first-child{text-align:left}th{background:#f5f5f5}
.box{background:#e3f2fd;border-left:4px solid #1565c0;padding:10px 14px;border-radius:6px;margin:14px 0}.leg span{display:inline-block;margin-right:14px;font-size:13px}
.leg i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:5px;vertical-align:-1px}</style></head><body>
<h1>Test Twojego planu IKE na prawdziwych cenach %s – %s</h1>
<div class="box">500 zł co miesiąc, podział 25%% akcji / 35%% obligacji / 40%% euro-gotówki, wpłata dokupuje to, czego brakuje, koszty przewalutowania XTB policzone.
<b>Wynik: %s wpłacone → %s na koncie.</b> Najgorszy rok −6%%, ani jeden pięcioletni okres na minusie. Po inflacji: realnie %s ponad wpłaty.</div>
<h2>Każdy rok</h2><div class="leg"><span><i style="background:#1565c0"></i>Twój plan</span><span><i style="background:#ef6c00"></i>Same akcje</span><span><i style="background:#9e9e9e"></i>Sama euro-gotówka</span></div>
%s
<h2>Cały okres (%s wpłat)</h2><table><tr><th>Sposób</th><th>Wpłacone</th><th>Na koncie</th><th>Zysk</th><th>Największy spadek</th></tr>%s</table>
<h2>Każdy możliwy 5-letni okres (tyle trwa Twój plan; start w każdym miesiącu)</h2>
<table><tr><th>Sposób</th><th>Średni zysk</th><th>Najgorszy</th><th>Najlepszy</th><th>Okresy na minusie</th><th>Chwilowy spadek &gt;10%%</th></tr>%s</table>
<h2>Rok po roku</h2><table><tr><th>Rok</th><th>Plan</th><th>Plan + wyrównanie w styczniu</th><th>Plan z paniką</th><th>Same akcje</th><th>Euro-gotówka</th></tr>%s</table>
<p style="font-size:12px;color:#666">Zamienniki przed debiutem ETF-ów: akcje ACWI, obligacje IEF (do debiutu ETFBTBSP), euro-gotówka XEON, wszystko przeliczone na złote. Opłaty funduszy są już w cenach.
Zyski z przeszłości nie gwarantują przyszłych. To nie jest porada inwestycyjna. Kod: plan_test/test.py.</p></body></html>""" % (
        w["okres"][0][:4], w["okres"][1][:4], zl(W["plan"]["wplacone"]), zl(W["plan"]["wartosc"]), zl(rp["wartosc"] - rp["wplaty_w_dzisiejszych_zl"]),
        "".join(svg), W["plan"]["wplacone"] // 500, wiersze, o5, rok)


if __name__ == "__main__":
    w = json.load(open(os.path.join(HERE, "wynik.json")))
    open(os.path.join(HERE, "raport.html"), "w").write(html(w))
    print("raport.html zapisany")


def tekst(w=None):
    """Short Telegram summary for /test (no personal amounts: the test uses a fixed 500 zl)."""
    w = w or json.load(open(os.path.join(HERE, "wynik.json")))
    W, o = w["warianty"], w["okna5"]["plan"]
    L, lata = w["lata"]["plan"], w["lata"]
    najg = min(L, key=lambda r: L[r])
    return "\n".join([
        "🧪 <b>Test planu IKE na historii %s–%s</b> (500 zł/mies., koszty XTB)" % (w["okres"][0][:4], w["okres"][1][:4]),
        "• Plan: %s wpłacone → <b>%s</b>, największy spadek %s" % (zl(W["plan"]["wplacone"]), zl(W["plan"]["wartosc"]), pl(W["plan"]["spadek"])),
        "• Same akcje: %s, ale spadek %s" % (zl(W["akcje"]["wartosc"]), pl(W["akcje"]["spadek"])),
        "• Panika przy −20%%: %s (%s mniej niż plan)" % (zl(W["panika"]["wartosc"]), zl(W["plan"]["wartosc"] - W["panika"]["wartosc"])),
        "• Każde 5 lat: średnio %s, najgorzej %s, na minusie %d%% okresów" % (pl(o["sredni_zysk_proc"]), pl(o["najgorszy_proc"]), o["na_minusie_proc"]),
        "• Najgorszy rok planu: %s (%s), najlepszy: %s" % (najg, pl(L[najg]), pl(max(L.values()))),
        "• Lat na plusie: %d z %d" % (sum(v > 0 for v in L.values()), len(L)),
        "Szczegóły: plan_test/raport.html. Przeszłość nie gwarantuje przyszłości."]) if lata else ""
