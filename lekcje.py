"""E1: cotygodniowa lekcja na grupie, z naszych własnych testów (dołączana do piątkowego podsumowania)."""
import datetime as dt

LEKCJE = [
    "Koszty zjadają handel dzienny: ORB na 5 000 USD przy prowizji XTB ponad limit obrotu dałby −92,7% w 61 sesji, "
    "bez prowizji −30,6%.",
    "Jeden dobry miesiąc to nie dowód: przy 41% trafień seria 5 strat z rzędu zdarza się regularnie.",
    "Losuj całe dni, nie transakcje: spółki jednego dnia ruszają się razem, więc pewność z pojedynczych transakcji "
    "jest zawyżona (tak odpadły warianty B5 i B7).",
    "Dobra przeszłość spółki nie przeszła na przyszłość: spółki wybrane po wynikach z pierwszej połowy sesji "
    "w drugiej połowie wypadły gorzej niż reszta.",
    "Czekanie na spadek kosztuje: od 1993 r. wpłaty od razu dały 1,73 mln USD, czekanie na −10% tylko 1,37 mln.",
    "W kryzysie 2008 akcje świata spadły o 47% w dolarach, ale tylko o 20% w złotych, bo osłabił się złoty. "
    "Nie ma gwarancji, że następnym razem będzie tak samo.",
    "Obligacje też spadają: ETF polskich obligacji stracił 14,5% w 2022. Obligacje detaliczne EDO nie tracą "
    "na wartości, bo ich cena się nie zmienia.",
    "Reguły zapisuj przed testem: inaczej zawsze znajdzie się wariant, który „działał” w przeszłości.",
    "Podatek Belki liczy się od wyniku z całego roku, a strata zmniejsza podatek w kolejnych 5 latach.",
    "Kopiowanie znanych inwestorów (13F) i zakupów insiderów nie dało przewagi nad rynkiem w naszych testach.",
    "Rotacja ETF-ów pobiła SPY tylko o 0,7 pkt rocznie przy spadku −48%: przewaga mała, ryzyko duże.",
    "Na IKE sprzedaż i przestawianie ETF-ów są bez podatku, więc wpłaty mogą swobodnie przywracać podział.",
]


KURS_START = dt.date(2027, 1, 8)   # the first Friday after the first deposit
KURS = [
    "IKE to zwykłe konto inwestycyjne z jedną różnicą: zysk jest bez podatku Belki, jeśli wypłacisz po 60. roku życia "
    "(albo po 55. z uprawnieniami emerytalnymi). Wcześniejszy zwrot: 19% od zysku, jak na zwykłym koncie.",
    "IKZE: wpłata obniża podatek co roku (zwrot 12% albo 32%), ale wypłata przed 65. rokiem życia jest doliczana do "
    "dochodu. Po 65.: 10% od całości. Każdy może mieć jedno IKE i jedno IKZE.",
    "ETF to koszyk wielu spółek albo obligacji w jednym zakupie. VWCE ma ok. 3 700 spółek z całego świata; jedna "
    "upadłość prawie go nie rusza.",
    "Akumulujący ETF (np. VWCE) sam dokupuje za dywidendy, więc nie ma przelewów do rozliczania. Na IKE i tak nie "
    "płacisz podatku od dywidend.",
    "Obligacje EDO: 10 lat, w pierwszym roku stałe oprocentowanie, potem inflacja + marża. Cena się nie zmienia, więc "
    "nie spadają jak ETF obligacji; wcześniejszy wykup kosztuje 3 zł od obligacji.",
    "Koszty po cichu: opłata funduszu (TER, np. 0,19% rocznie), przewalutowanie (XTB 0,5% na ETF-ach w euro) i spread. "
    "Przez 5 lat to może być kilkaset złotych.",
    "Spadek o 10–20% w akcjach zdarza się średnio raz na kilka lat. Przy regularnych wpłatach kupujesz wtedy taniej; "
    "najdroższy błąd to sprzedaż w panice.",
    "Podział między akcje a bezpieczną część decyduje o spadkach bardziej niż wybór konkretnego funduszu. Zmieniaj "
    "go rzadko i tylko z ważnego powodu, nie po złym tygodniu.",
]


def lekcja(dzis=None):
    dzis = dzis or dt.date.today()
    tydzien = (dzis - KURS_START).days // 7
    if 0 <= tydzien < len(KURS):
        return "🎓 <b>Kurs IKE, lekcja %d z %d:</b> %s" % (tydzien + 1, len(KURS), KURS[tydzien])
    return "📚 <b>Lekcja tygodnia:</b> " + LEKCJE[dzis.isocalendar()[1] % len(LEKCJE)]
