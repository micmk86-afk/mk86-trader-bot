# Testy pomysłów ze 102 filmów YouTube o handlu z Claude (reguła zapisana 26.12.2026, PRZED liczeniem). To nie jest porada inwestycyjna.
Dane: Yahoo (open, high, low, close skorygowane), dzienne. Koszt: 0,1% za stronę (akcje/ETF/indeksy), 0,2% (krypto).
Rynki U30: SPY QQQ IWM DIA XLK XLF XLE XLV XLY XLP XLI XLU XLB GLD USO TLT IEF HYG EEM EFA AAPL MSFT NVDA AMZN JPM XOM JNJ BTC-USD ETH-USD ^GDAXI.
Podział: wybór ustawień 2010–2017 (jedno ustawienie wspólne dla wszystkich rynków), ocena tylko 2018–2026 (dane, których wybór nie widział).
Sygnał na zamknięciu dnia t, wejście i wyjście po otwarciu dnia t+1 (bez zaglądania w przyszłość).
„Losowy bliźniak” (test rzutu monetą z filmów): 200 wersji z tą samą liczbą transakcji i tymi samymi długościami trzymania, ale losowymi dniami wejścia w tym samym okresie.
Strategia „bije bliźniaka” na rynku, gdy jej zysk po kosztach > mediana 200 bliźniaków.
Korekta Bonferroniego: 6 testów, próg p < 0,0083.

- F1 odwrót do średniej (film „9000 strategii”: tylko to przetrwało): kupno gdy RSI(n) < L, wyjście gdy RSI(n) > 50 lub po 10 sesjach.
  Siatka n ∈ {2, 5, 14}, L ∈ {10, 20, 30}. Zaliczony: bije bliźniaka na ≥ 20/30 rynków (dwumianowo p < 0,0083) ORAZ mediana Sharpe'a po kosztach (dni w rynku) > 0,5.
- F2 wybicie z kanału (film „10 000 strategii”: wybicia najczęściej biły los): kupno przy zamknięciu nad maksimum N sesji, wyjście pod minimum N/2 sesji, N ∈ {20, 55, 100}.
  Zaliczony jak F1.
- F3 „trzy części” Groka (film o turnieju AI): 1/3 w indeksie, gdy cena > SMA50, 1/3 gdy > SMA150, 1/3 gdy > SMA200, reszta gotówka 0%.
  QQQ (od 1999) i SPY (od 1993). Zaliczony: wyższy stosunek zysku rocznego do największego spadku (Calmar) niż kupno i trzymanie w obu połowach okresu na obu rynkach.
- F4 IBS (strategia Gemini: zamknięcie w dolnych 20% zakresu dnia): kupno na zamknięciu, sprzedaż na następnym zamknięciu, SPY QQQ IWM DIA, koszt 0,05% za stronę.
  Wybór progu {0,1; 0,2; 0,3} na 1993–2012, ocena 2013–2026. Zaliczony: średni zysk na transakcję po kosztach > 0 z t > 2,64 na ≥ 3 z 4 rynków ORAZ bije bliźniaka na ≥ 3 z 4.
- F5 wyłącznik „zanik przewagi” (Claude w turnieju AI): ustawienie z F1/F2/F4 handluje tylko, gdy jego wynik „na papierze” z ostatnich 2 lat jest dodatni.
  Zaliczony: poprawia Sharpe'a 2018–2026 na ≥ 2/3 rynków (dwumianowo p < 0,0083) w co najmniej jednej z F1/F2/F4.
- F6 przerwa po 3 stratach z rzędu (film „10 lakh przez 30 dni”): po 3 kolejnych stratnych transakcjach brak wejść przez 3 sesje.
  Zaliczony jak F5.
Każdy zaliczony test przechodzi kontrolę po fakcie (czy wynik nie pochodzi z jednego rynku, jednego roku lub kosztów).
