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


# After the IKE course: the investor school (SZKOLA_INWESTORA.md), one level step per Friday
SZKOLA = [
    "Poziom 1 – własne finanse: najpierw poduszka 3–6 miesięcy wydatków i spłata drogich długów. Inwestowanie bez "
    "poduszki kończy się sprzedażą w złym momencie.",
    "Poziom 1 – cel i horyzont: pieniądze potrzebne w 1–3 lata nie idą w akcje. S&P 500 trzymane rok tracił w 22% "
    "przypadków, trzymane 10 lat w 4%.",
    "Poziom 1 – ryzyko a zysk: wyższy oczekiwany zysk zawsze oznacza głębsze spadki po drodze. Najpierw ustal, ile "
    "możesz stracić bez paniki, potem wybieraj podział.",
    "Poziom 1 – procent składany i inflacja: 500 zł miesięcznie przez 30 lat to 180 000 zł wpłat, a typowo ok. "
    "440 000 zł na koniec (/horyzont). Liczy się wynik po inflacji.",
    "Poziom 2 – akcje: kupując akcję, stajesz się współwłaścicielem firmy. Zarabiasz, gdy firma rośnie i dzieli się "
    "zyskiem; nikt nie gwarantuje ani jednego, ani drugiego.",
    "Poziom 2 – obligacje: pożyczasz pieniądze państwu albo firmie. Detaliczne skarbowe (EDO, COI) nie zmieniają "
    "ceny; ETF obligacji może spaść, jak w 2022 r. (−14,5%).",
    "Poziom 2 – ETF: jeden zakup, setki albo tysiące spółek. Najprostszy sposób, żeby upadek jednej firmy nie "
    "zrujnował portfela.",
    "Poziom 2 – zlecenia: zlecenie z limitem chroni przed złą ceną; spread (różnica kupna i sprzedaży) to ukryty "
    "koszt każdej transakcji, większy przy małej płynności.",
    "Poziom 2 – czego unikać: CFD i dźwignia. Według ostrzeżeń KNF większość klientów na nich traci. Jeśli nie umiesz "
    "wytłumaczyć produktu w dwóch zdaniach, nie kupuj go.",
    "Poziom 3 – koszty: 0,5% przewalutowania, 0,14% opłaty funduszu, spread. Pojedynczo grosze, przez lata tysiące. "
    "Koszty to jedyna część wyniku, którą kontrolujesz w 100%.",
    "Poziom 3 – podatki: Belka 19% od zysku, PIT-38 do 30 kwietnia, stratę odliczasz przez 5 lat. IKE i IKZE "
    "chronią przed podatkiem, jeśli trzymasz się zasad wypłaty.",
    "Poziom 3 – bezpieczeństwo: sprawdzaj licencję w KNF i listę ostrzeżeń publicznych. „Gwarantowany zysk” i presja "
    "czasu to typowe znaki oszustwa.",
    "Poziom 4 – podział portfela decyduje o spadkach: 25% akcji przy ich spadku o 40% to ok. 10% całego portfela. "
    "Wybór konkretnego funduszu ma dużo mniejsze znaczenie.",
    "Poziom 4 – dywersyfikacja: z 505 spółek S&P 500 z 2016 r. 22% zniknęło w ciągu 10 lat (przejęcia, wycofania). "
    "Szeroki koszyk przeżywa takie zmiany bez szwanku.",
    "Poziom 4 – regularność: wpłaty od razu dały więcej niż czekanie na spadek o 10% (1,73 vs 1,37 mln USD od 1993 r. "
    "w naszym teście). Zgadywanie momentu kosztuje.",
    "Poziom 5 – sprawozdania: patrz na przychody, zysk, gotówkę z działalności i dług. Zysk na papierze bez gotówki "
    "to sygnał ostrzegawczy.",
    "Poziom 5 – wskaźniki: C/Z, ROE, marża mają sens tylko w porównaniu z branżą i historią spółki. Niskie C/Z bywa "
    "okazją, a bywa ostrzeżeniem przed kłopotami.",
    "Poziom 5 – analiza techniczna: opisuje przeszłość. W naszych testach RSI, wybicia, luki i złoty krzyż nie dały "
    "przewagi po kosztach na nowych danych.",
    "Poziom 6 – makro: stopy procentowe, inflacja i kurs złotego ruszają całym rynkiem. W 2008 r. słaby złoty "
    "zamienił spadek akcji świata z −47% w dolarach na ok. −20% w złotych.",
    "Poziom 6 – katalizatory: wyniki spółek i decyzje banków centralnych rynek wycenia w minuty. Przewaga z dnia "
    "decyzji Fed istniała do 2011 r., potem zniknęła.",
    "Poziom 7 – psychologia: strata boli ok. dwa razy bardziej niż cieszy taki sam zysk. Dlatego plan na kryzys "
    "piszemy zawczasu (/kryzys).",
    "Poziom 7 – statystyka: przy 100 próbach ok. 5 da „istotny” wynik przypadkiem. Zrobiliśmy 119 prób – i zero "
    "prawdziwie zaliczonych strategii (/wiedza).",
    "Poziom 7 – testowanie: reguła przed testem, koszty, nowe dane, drugi rynek, uczciwy skład spółek. Bez tego każdy "
    "pomysł wygląda genialnie na historii.",
    "Poziom 7 – pokora: większość zawodowych zarządzających nie bije indeksu po kosztach. Specjalista wie, czego nie "
    "da się przewidzieć, i buduje plan, który tego nie wymaga.",
]
SZKOLA_START = KURS_START + dt.timedelta(weeks=len(KURS))


def lekcja(dzis=None):
    dzis = dzis or dt.date.today()
    tydzien = (dzis - KURS_START).days // 7
    if 0 <= tydzien < len(KURS):
        return "🎓 <b>Kurs IKE, lekcja %d z %d:</b> %s" % (tydzien + 1, len(KURS), KURS[tydzien])
    t2 = (dzis - SZKOLA_START).days // 7
    if 0 <= t2 < len(SZKOLA):
        return "🏫 <b>Szkoła inwestora, lekcja %d z %d:</b> %s" % (t2 + 1, len(SZKOLA), SZKOLA[t2])
    return "📚 <b>Lekcja tygodnia:</b> " + LEKCJE[dzis.isocalendar()[1] % len(LEKCJE)]
