"""Weekly list of new videos from chosen Polish market YouTube channels (public RSS feeds, no key needed).
Used in the Friday report (raport_tygodniowy.tekst). Titles are shown as data only."""
import concurrent.futures as cf, datetime as dt, html, re, urllib.request

KANALY = {"UCCJJbk-s8G0HM-3IK9CnzEg": "Kacper Snela", "UCILwajCs145hxNvB4nckALg": "XTB Polska",
          "UC8SBeyJCWWi0rgBuRJmG9iw": "Gospodarka bez Iluzji", "UC3JgUN78v4RX3saWqmCEV1g": "Marcin Tuszkiewicz",
          "UCtTpDSRTegHewCxP9GTUaXQ": "FXMAG", "UC7MTGFfIn1Hht3ZMQxnZBhA": "Pankracy",
          "UCG4T6bLDq2TdAdRAp2GDOCw": "Zawód Inwestor", "UCylP2kZTge3772DQCuYJ8fg": "Inwestowanie przy kawie"}


def parsuj(xml, dni=7, dzis=None):
    dzis = dzis or dt.datetime.utcnow()
    out = []
    for e in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        vid = re.search(r"<yt:videoId>([^<]+)</yt:videoId>", e); tyt = re.search(r"<title>([^<]*)</title>", e)
        pub = re.search(r"<published>([0-9T:\-]{19})", e)
        if vid and tyt and pub and dzis - dt.datetime.fromisoformat(pub.group(1)) <= dt.timedelta(days=dni):
            out.append((pub.group(1)[:10], html.unescape(tyt.group(1)).strip(), "https://youtu.be/" + vid.group(1)))
    return out


def _kanal(cid):
    u = "https://www.youtube.com/feeds/videos.xml?channel_id=" + cid
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=8).read().decode("utf-8", "replace")


def nowe(dni=7, pobierz=_kanal):
    def jeden(cid):
        try:
            return [(KANALY[cid],) + x for x in parsuj(pobierz(cid), dni)]
        except Exception:
            return []
    with cf.ThreadPoolExecutor(8) as ex:
        return sorted((x for lst in ex.map(jeden, KANALY) for x in lst), key=lambda x: x[1], reverse=True)


def tekst(filmy, maks=12):
    if not filmy:
        return ""
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    L = ["<b>Nowe filmy na obserwowanych kanałach:</b>"]
    L += ['• %s: <a href="%s">%s</a>' % (k, u, esc(t[:90])) for k, d, t, u in filmy[:maks]]
    L.append("Napisz, który film przeanalizować: wyciągnę reguły i sprawdzę je na danych.")
    return "\n".join(L)


if __name__ == "__main__":
    print(tekst(nowe()) or "brak nowych filmów lub brak dostępu do YouTube")
