# Wyniki testu zakupów insiderów (21.12.2026)

Reguła: `insider/REGULA.md`, zapisana przed wynikami. 10 658 zdarzeń z lat 2021 – I kw. 2026, 2 811 spółek.
Notowań z Yahoo brak dla 1 837 zdarzeń (głównie spółki wycofane z giełdy). To zawyża wynik, a mimo to jest on ujemny.

| Wariant (koszt 0,1%) | Transakcji | Średnio nad SPY | 95% przedział (losowanie miesięcy) |
|---|---|---|---|
| wszystkie, 3 miesiące | 4 918 | −1,10% | [−2,40; +0,17] |
| grupowe (≥2 insiderów), 3 miesiące | 2 201 | −1,20% | [−2,86; +0,44] |
| wszystkie, 6 miesięcy | 4 161 | −3,11% | [−4,85; −1,62] |
| grupowe, 6 miesięcy | 1 961 | −3,81% | [−5,92; −1,73] |
| duże spółki (tickers.txt), 3 miesiące | 402 | +1,49% | [−1,21; +4,24] |

Werdykt według reguły: **nie działa**. Żaden wariant nie ma dolnej granicy powyżej zera, a 6-miesięczne są wyraźnie pod SPY.

Sprawdzenie dodatkowe (nie było w regule): insiderzy kupują głównie małe spółki, a te w latach 2021–2026 przegrywały z dużymi. Względem indeksu małych spółek (IWM) wynik jest bliski zera (3 miesiące +0,15%, przedział [−1,07; +1,36]), więc i tak bez przewagi.

Skrypty: `insider/events.py` (zdarzenia z danych SEC), `insider/prices.py` (notowania), `insider/test.py` (test).
