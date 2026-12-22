# Test strategii z kanałów YouTube podesłanych 22.12.2026 (zapisane przed wynikami)

Przejrzane: 19 kanałów i 2 aplikacje (eToro, Trade Republic). Konkretne, sprawdzalne reguły podaje tylko
kanał Data Trader (946 tys. widzów). Pozostałe to reklamy i recenzje brokerów, poradniki obsługi platform,
finanse osobiste, matematyka maturalna albo „smart money” bez reguł liczbowych.

Źródło: napisy filmów Data Trader:
- sbKTRVWppZY „70% Win Rate MACD + Parabolic SAR + 200 EMA (Proven 100 Trades)”: autor podaje 69% trafień na EURUSD 30 min.
- HZl9ZMLjJBc „First Pullback”.
- ExvoIqNglOk „SLC”: stochastyk z „własnymi ustawieniami” pokazanymi tylko na ekranie, struktura oceniana na oko,
  więc nie da się go odtworzyć regułą i NIE jest testowany.

Dane: świece 1-godzinne z Yahoo, ostatnie ~730 dni: 6 par walutowych (EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF)
i spółki z tickers.txt bota. Dodatkowo EURUSD 30 min (ostatnie 60 dni) jako sprawdzenie warunków z filmu.
Koszty: waluty 0,01% na stronę, akcje 0,05% na stronę. Gdy w jednej świecy padają stop i cel, liczy się stop.

## D1. MACD + Parabolic SAR + EMA 200 (ustawienia domyślne: MACD 12/26/9, SAR 0,02/0,2)
- Kupno: zamknięcie nad EMA200, linia MACD nad sygnałową, SAR pod świecą, i na tej świecy albo MACD właśnie
  przeciął sygnałową w górę, albo SAR właśnie przeskoczył pod świecę, a przecięcie MACD było najwyżej 5 świec temu.
- Wejście po otwarciu następnej świecy. Stop = wartość SAR ze świecy sygnału. Cel = 1R. Sprzedaż lustrzanie.
- Wariant dodatkowy (porada z filmu): stop najdalej 0,7% od wejścia (tylko informacyjnie, nie zmienia werdyktu).

## D3. First pullback z Fibonacci 61,8%
- Szczyty/dołki: ±2 świece. Odwrócenie w górę: zamknięcie nad ostatnim szczytem, gdy dwa poprzednie szczyty
  były malejące (był trend spadkowy), i MACD nad sygnałową.
- Fala = od najniższego dołka przed wybiciem do szczytu potwierdzonego po wybiciu.
- Zlecenie z limitem kupna na 61,8% cofnięcia, stop na 78,6%, cel = szczyt fali. Zlecenie wygasa po 30 świecach
  albo gdy cena przebije szczyt fali przed realizacją. Sprzedaż lustrzanie.

## Werdykt (każda strategia osobno)
- Średni wynik na transakcję w R po kosztach > 0, dolna granica 95% przedziału (bootstrap po dniach) > 0,
  wynik dodatni w obu połowach okresu i osobno dla walut i dla akcji.
- Strategia, która przejdzie, trafia do bota tylko jako papierowy sygnał.
