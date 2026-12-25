# 7 testów „jak być dobrym traderem” (reguły zapisane 25.12.2026, przed liczeniem)
Dane: wykresy_yt/ohlcv.json.gz (48 instrumentów: 33 USA + 15 GPW, świece dzienne 2005–2025, ceny bez dywidend),
w teście 2 ETF-y klas aktywów z Yahoo (ceny z dywidendami). Koszt kupna na stronę: USA 0,05%, GPW 0,2%.
**Bazowa strategia (T1, T3–T7):** trend SMA20/50 tylko na wzrost (pomysł D2 z laboratorium): wejście po przecięciu SMA20 nad SMA50,
wyjście: stop 2×ATR(14), cel 4×ATR, przecięcie w dół albo 40 dni.
- **T1 trend na 20 latach:** zaliczony, gdy średni wynik netto na transakcję > 0 z t > 2,45 (Bonferroni na 7 testów)
  i obie połowy (2005–2014, 2015–2025) > 0. Opis: lata 2008 i 2022 osobno, USA i GPW osobno, porównanie z trzymaniem.
- **T2 trend 12-miesięczny na klasach aktywów:** SPY EFA EEM TLT IEF GLD VNQ (od 2005), co miesiąc trzymane po równo te z
  12-miesięcznym zwrotem > 0, reszta w SHY (krótkie obligacje). Zaliczony, gdy Sharpe wyższy i największy spadek mniejszy
  niż przy trzymaniu wszystkich 7 po równo (rebalans co miesiąc), w całym okresie i w obu połowach.
- **T3 wielkość pozycji** (transakcje z T1 po kolei według daty wyjścia): stała waga 10% kapitału; ryzyko 1% kapitału na
  transakcję (waga = 1% / odległość stopu, max 100%); waga odwrotna do zmienności (cel 1% dziennego ruchu, max 100%).
  Opis: wynik końcowy, największy spadek, stosunek wyniku do spadku.
- **T4 stop-loss:** T1 w 4 wersjach: stop 2×ATR (baza), bez stopu, ciasny stop 1×ATR, tylko czas (wyjście po 20 dniach).
  Opis: średnio na transakcję, t, trafność, najgorsza transakcja.
- **T5 serie strat (Monte Carlo):** 10 000 losowych kolejności transakcji z T1, waga 10%: rozkład najdłuższej serii strat
  i największego spadku (mediana, 95. percentyl).
- **T6 filtr rynku:** T1 tylko gdy instrument (i SPY dla USA, WIG20 przez PKO dla GPW: własny kurs) jest nad SMA200.
  Zaliczony, gdy średnia filtrowanych transakcji > średnia wszystkich i różnica ma t > 2,45.
- **T7 ile transakcji potrzeba:** dla T1 i dla pomysłów z laboratorium (lab/historia.json): n = (2 × odchylenie / średnia)²,
  czyli po ilu transakcjach średnia odróżnia się od zera.
