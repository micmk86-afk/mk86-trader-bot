"""Scam check for a pasted link or description of a "trading bot" (/oszustwo ...). Red flags come from the 15 scam-pattern
videos and reels found on 26.12.2026 (youtube/FILMY.md). It is a warning list, not proof either way."""
import re

FLAGI = [
    (r"arbitra", "„arbitraż między giełdami” – najczęstsza przykrywka w filmach-oszustwach"),
    (r"smart ?contract|kontrakt|deploy|wdr[oó][żz]", "„wdróż kontrakt” – kod kontraktu zwykle wysyła wpłatę oszustowi"),
    (r"wp[łl]a[ćc]|deposit|\bfund|zasil", "prośba o wpłatę do bota lub kontraktu"),
    (r"seed|fraz[aęy]|private key|klucz prywatny|connect wallet|po[łl][aą]cz portfel", "dostęp do portfela lub frazy – kradzież wszystkiego, co w nim jest"),
    (r"\bmev\b|sandwich|front.?run", "„bot MEV” – znany schemat kradzieży ETH"),
    (r"tr\.ee|bit\.ly|tapmy|linktr|t\.me/", "skrócony link lub kanał Telegram zamiast kodu do sprawdzenia"),
    (r"\$ ?\d[\d,.]*k? ?(/|na|per|a|in) ?(day|dzie[ńn]|24 ?h)|\d+ ?% ?(dziennie|daily|a day)|dziennie \d", "obiecany zysk dzienny"),
    (r"gwarant|guarant|bez ryzyka|risk.?free|100 ?% win|pewny zysk", "gwarancja zysku – na rynku nie istnieje"),
    (r"memecoin|pepe|doge|shib|bonk|pump\.fun|solana", "memecoiny – tokeny bez wartości, łatwe do zrzucenia przez twórcę"),
    (r"druckenmiller|donchian|john w\.? henry|buffett|musk", "nazwisko znanej osoby w nazwie kanału lub reklamy"),
    (r"utworzone przez si|ai.?generated|komentarze s[aą] wy[łl][aą]czone|comments (are )?off", "treść z AI lub wyłączone komentarze"),
    (r"paper session|demo|symulac", "wynik z konta na niby pokazany jak prawdziwy zysk"),
]


def ocena(tekst):
    t = (tekst or "").lower()
    if not t.strip():
        return ("🛡 <b>Sprawdzanie oszustw</b>\nWklej link albo opis po komendzie, np.\n"
                "/oszustwo bot arbitrażowy, wdróż kontrakt i wpłać 0,5 ETH, link tr.ee/...")
    traf = [opis for wz, opis in FLAGI if re.search(wz, t)]
    if len(traf) >= 3:
        w = "🔴 <b>Bardzo podobne do znanych oszustw</b> (%d sygnałów)." % len(traf)
    elif traf:
        w = "🟠 <b>Uwaga</b> – %d sygnał(y) ostrzegawcze." % len(traf)
    else:
        w = "🟢 Nie widzę typowych sygnałów oszustwa (to jeszcze nie znaczy, że strategia zarabia)."
    lin = [w] + ["• " + x for x in traf]
    lin += ["", "<i>Prawdziwy bot pokazuje reguły, wyniki z kosztami i porównanie z kupnem i trzymaniem; nigdy nie prosi o wpłatę do siebie "
            "ani o dostęp do portfela. To nie jest porada inwestycyjna.</i>"]
    return "\n".join(lin)
