# Mniej transakcji, mniej kosztów: poprawki traderów etf5m i krypto24 (reguła zapisana 25.12.2026, przed liczeniem)
Powód: w etf5m i krypto24 sygnał bez kosztów ≈ 0, a koszty (0,06% i 0,2% za transakcję) dają stratę. Poprawki zmniejszają
liczbę transakcji. Te same dane co w testach bazowych (ETF: data-5m, 64 sesje; krypto: ok. 60 dni 5-min z Yahoo), te same koszty.
Świece 1-godzinne zbudowane z 5-minutowych (od otwarcia sesji ETF 9:30 NY / od północy UTC dla krypto); średnie liczone na ciągłej
serii (z poprzednich dni), VWAP od początku dnia; pozycje zamykane na ostatniej świecy dnia.
- **A:** sygnał jak w bazie (EMA9/21 przecięcie + VWAP), ale na świecach 1-godzinnych; stop i cel 2× większe
  (ETF 0,8% / 1,6%, krypto 1,6% / 3,2%); najwyżej 20 wejść dziennie.
- **B:** A + filtr trendu: kup tylko gdy cena > EMA50 (1 h), short tylko gdy < EMA50.
- **C:** B + najwyżej 3 wejścia dziennie.
6 prób (3 warianty × 2 rynki), korekta Bonferroniego: wariant zaliczony na rynku, gdy średni wynik netto na transakcję > 0,
t-stat > 2,64 i obie połowy dni mają średnią > 0. Opis dodatkowy: wynik brutto (bez kosztów) i liczba transakcji.
Jeśli żaden wariant nie przejdzie, tradery na papierze zostają bez zmian (porównanie na żywo z testem bazowym).
