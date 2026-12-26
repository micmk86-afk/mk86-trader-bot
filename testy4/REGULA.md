# Cztery testy (26.12.2026, zapisane PRZED liczeniem)

Wspólne: dane dzienne Yahoo (adjclose), koszty jak w XTB przy kupnie w USD z PLN: 1,73% za wejście+wyjście (spread ~0,73% + 2 × 0,5% marży).
Próg zaliczenia: t > 2,9 (Bonferroni dla ok. 12 porównań w czterech testach). Wejścia nakładające się w czasie liczę jako średnią na rynek,
a t-statystykę liczę między rynkami (nie między pojedynczymi wejściami), żeby nie zawyżać pewności.

## T1. Stop podążający (trailing stop)
Rynki: 20 dużych spółek USA (AAPL MSFT NVDA AMZN GOOGL META TSLA AMD NFLX ADBE CRM ORCL INTC CSCO QCOM AVGO JPM XOM KO PFE) + SPY QQQ ^GDAXI ^N225 EEM GLD; 2010–2026.
Wejście co 5 sesji na zamknięciu, horyzont 250 sesji. Warianty: stop podążający 10/20/30% (od najwyższego zamknięcia od wejścia), stały stop 10/20/30% od wejścia.
Po stopie gotówka 0%. Zaliczony wariant: średnia różnica wobec trzymania > 0 z t > 2,9 między 26 rynkami. Dodatkowo raportuję najgorszy wynik i 5% najgorszych (ochrona).

## T2. Spółki po debiucie giełdowym (IPO)
Duże debiuty w USA 2012–2025 dostępne w Yahoo (lista w test.py; spółki wycofane z giełdy nie mają danych – to błąd przeżycia, wynik będzie ZA DOBRY).
Start: zamknięcie 25. sesji po debiucie (tyle ma dziś Anthropic). Mierzę wynik po 21/63/126/250 sesjach oraz wobec SPY w tym samym czasie.
Podgrupa: spółki, które w pierwszych 25 sesjach wzrosły o ponad 30% od pierwszego zamknięcia. Opisowy; „przewaga” tylko gdy mediana wobec SPY po 250 sesjach > 0
i co najmniej 60% spółek bije SPY.

## T3. Kalendarz giełdowy
S&P 500 (^GSPC od 1950) i WIG. (a) „Sprzedaj w maju”: średni miesięczny wynik listopad–kwiecień minus maj–październik;
(b) efekt stycznia: styczeń minus reszta miesięcy; (c) przełom miesiąca: ostatnia sesja + 3 pierwsze sesje minus pozostałe (dziennie).
Zaliczony efekt: t > 2,9 na S&P w latach 2000–2026 (próba „po publikacji” tych efektów) ORAZ ten sam znak na WIG.

## T4. Dryf po wynikach kwartalnych
40 dużych spółek USA, kwartalny zysk na akcję (EPS) z SEC (companyfacts, data złożenia raportu = „filed”). Niespodzianka = (EPS − EPS sprzed 4 kwartałów) / odchylenie
tych zmian z 8 poprzednich kwartałów. Wejście na otwarciu sesji po dniu złożenia. Wynik po 60 sesjach minus SPY w tym samym czasie.
Zaliczony: średnia różnica (górny kwintyl niespodzianki minus dolny) > 0 z t > 2,9 i dodatnia w obu połowach okresu.
