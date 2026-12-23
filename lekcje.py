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


def lekcja(dzis=None):
    dzis = dzis or dt.date.today()
    return "📚 <b>Lekcja tygodnia:</b> " + LEKCJE[dzis.isocalendar()[1] % len(LEKCJE)]
