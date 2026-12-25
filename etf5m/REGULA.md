# Papierowy trader ETF na świecach 5-minutowych (reguła zapisana 25.12.2026, przed liczeniem)
Prośba: „co 5 minut, do 20 transakcji ETF dziennie, kup i sprzedaj, zapisuj zyski i straty”. Tylko na papierze, bez prawdziwych zleceń.
ETF-y (17): SPY QQQ IWM DIA XLK XLF XLE XLV XLI XLY XLP XLU GLD SLV EEM EFA HYG.
Reguła z teorii wykresów (trend + średnie + VWAP), na zamkniętych świecach 5-min, sesja USA:
- **Kup (long):** EMA9 przecina w górę EMA21 i zamknięcie > VWAP sesji.
- **Sprzedaj na krótko (short, gra na spadek):** EMA9 przecina w dół EMA21 i zamknięcie < VWAP.
- Wejście po cenie zamknięcia świecy sygnału, tylko 10:00–15:30 czasu Nowego Jorku; jedna pozycja na ETF.
- **Wyjście:** przeciwne przecięcie średnich, stop −0,4%, cel +0,8% (sprawdzane na high/low świecy, stop pierwszy), albo 15:50.
- Najwyżej 20 wejść dziennie łącznie; 1000 USD na transakcję; koszt 0,03% przy wejściu i przy wyjściu.
**Sprawdzian na archiwum (data-5m, wszystkie sesje do 24.12.2026):** zaliczona, gdy średni wynik netto na transakcję > 0,
t-stat > 2 i obie połowy sesji (pierwsza i druga połowa dni) mają średnią > 0. Jedna próba.
Niezależnie od wyniku trader działa dalej na papierze od 28.12.2026 i zapisuje każdą transakcję (paper/etf5m.json),
z podsumowaniem dnia na Telegramie po zamknięciu sesji.
