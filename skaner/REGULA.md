# Skanowanie techniczne (szukanie momentu wejścia): reguły testu (zapisane 24.12.2026, przed liczeniem)

Pytanie: czy typowe reguły skanerów z poradników („rutyna 15–30 minut dziennie”) dają przewagę?

**Spółki**: 60 dużych spółek z USA (20 z listy bota + 40 z S&P 500, spis w test.py), ceny dzienne z dywidendami
z Yahoo, ostatnie 10 lat. Uwaga: dzisiejsza lista dużych spółek faworyzuje te, którym się udało (zawyża wyniki).

**Reguły (sygnał na zamknięciu dnia, skan po sesji):**
- S1 wybicie na nowy szczyt 52 tygodni przy obrocie ≥ 1,5 × średnia z 20 dni,
- S2 luka w górę ≥ 3% na otwarciu przy obrocie ≥ 2 × średnia z 20 dni,
- S3 RSI(14) < 30 (wyprzedanie, gra na odbicie),
- S4 złoty krzyż: średnia 50 dni przecina w górę średnią 200 dni,
- S5 korekta w trendzie: zamknięcie nad średnią 200 dni i RSI(14) < 40.
Ta sama spółka: kolejny sygnał tej samej reguły dopiero po 10 sesjach.

**Wynik**: kupno na otwarciu następnej sesji, sprzedaż na zamknięciu po 5 i po 20 sesjach; wynik minus zwrot SPY
w tym samym czasie, minus 0,1% kosztów.

**Ocena**: lata 2016–2020 tylko do porównania; o zaliczeniu decydują lata od 2021. Reguła zaliczona, gdy dla 20 sesji
średni wynik po kosztach jest dodatni, a 95% przedział z losowania całych miesięcy nie obejmuje zera. Pięć reguł to
pięć prób: przy samym przypadku jedna może wyjść „zaliczona”, więc zaliczenie to tylko kandydat do obserwacji.
Wynik nie zmienia bota ORB.

## Sprawdzenie S3 (dopisane 24.12.2026 po pierwszym wyniku, przed liczeniem sprawdzenia)
S3 jako jedyna zaliczyła. Zanim uznamy ją za kandydata: (1) przedział 99% (poprawka na 5 prób) od 2021 r. musi
być powyżej zera; (2) ta sama reguła na 31 spółkach z GPW (lista z raporty/test.py), wynik ponad średnią tych spółek,
koszt 0,4%, lata od 2016: średni wynik 20 sesji po kosztach dodatni i przedział 95% powyżej zera.
