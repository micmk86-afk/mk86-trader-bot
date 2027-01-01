# Papierowy trader kryptowalut 24/7 na świecach 5-minutowych (reguła zapisana 25.12.2026, przed liczeniem)
Prośba: „kryptowaluty całodobowo, przez 24h kupuj i sprzedawaj, ucz się czytać wykresy i sprawdzaj z bieżącym rynkiem”.
Tylko na papierze, bez prawdziwych zleceń. Kryptowaluty (7): BTC ETH SOL XRP BNB ADA DOGE (Yahoo, para z USD).
Reguła jak w etf5m (teoria wykresów: trend + średnie + VWAP), na zamkniętych świecach 5-min, doba UTC:
- **Kup:** EMA9 przecina w górę EMA21 i zamknięcie > VWAP doby. **Short:** EMA9 w dół EMA21 i zamknięcie < VWAP.
- Średnie liczone z 30 świec rozgrzewki z poprzedniej doby; wejścia 00:30–23:00 UTC; jedna pozycja na monetę.
- **Wyjście:** przeciwne przecięcie, stop −0,8%, cel +1,6% (stop pierwszy), albo 23:55 UTC (zamknięcie doby).
- Najwyżej 20 wejść na dobę; 1000 USD na transakcję; koszt 0,1% przy wejściu i przy wyjściu (prowizja + spread).
**Sprawdzian:** ostatnie ok. 60 dni świec 5-min z Yahoo (najdłużej, ile Yahoo daje). Zaliczona, gdy średni wynik netto na
transakcję > 0, t-stat > 2 i obie połowy dni mają średnią > 0. Jedna próba.
Niezależnie od wyniku trader działa na papierze całą dobę (paper/krypto24.json), z jednym podsumowaniem doby na Telegramie rano.

**Dopisek (26.12.2026, po 1. dobie na żywo, przed wnioskami): sprawdzian na żywo.** Trader działa na papierze 90 dób (26.12.2026–25.03.2027).
Co miesiąc (26. dnia) poranne podsumowanie dostaje stan pośredni; 26.03.2027 – werdykt na żywo: zaliczony, gdy średni wynik na transakcję po kosztach > 0,
t-stat > 2 i obie połowy dób mają średnią > 0 (te same progi co w historii). Niezaliczony → trader zostaje wyłączony z podsumowań.

**Dopisek (1.01.2027): wyłączony wcześniej, na prośbę użytkownika.** Po 7 dobach na żywo: 135 transakcji, −342 USD
(1000 USD każda, po kosztach 0,1%/str.), średnio −0,25% na transakcję. Harmonogram zdjęty z workflow krypto24.yml;
dane zostają w paper/krypto24.json. Werdykt 90-dniowy nie zostanie wydany. Lekcje: LEKCJE_KRYPTO24.md.
