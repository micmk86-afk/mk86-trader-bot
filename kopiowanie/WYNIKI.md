# Wyniki testu kopiowania portfeli 13F (21.12.2026)

Reguła: `kopiowanie/REGULA.md`, zapisana przed wynikami. 473 raporty z lat 2014–2026, wymiana portfela
w pierwszej sesji po złożeniu każdego raportu, koszt 0,2% na kwartał (konto USD).

| Strategia | Kwartałów | Rocznie | SPY w tym czasie | Średnia nadwyżka na kwartał | 95% przedział | 2014–19 | 2020–26 |
|---|---|---|---|---|---|---|---|
| Buffett | 51 | +10,5% | +13,3% | −0,56% | [−1,58; +0,54] | −1,18% | −0,01% |
| Gates | 51 | +12,9% | +13,3% | −0,08% | [−1,39; +1,24] | −0,18% | +0,01% |
| Ackman | 38 | +16,8% | +15,5% | +0,43% | [−1,40; +2,27] | +1,49% | −0,11% |
| Burry | 23 | +13,9% | +11,1% | +1,55% | [−2,84; +6,34] | −3,29% | +3,25% |
| Druckenmiller | 46 | +17,3% | +13,2% | +1,27% | [−0,69; +3,32] | +0,65% | +1,71% |
| Tepper | 37 | +10,6% | +12,6% | −0,34% | [−2,31; +1,63] | −2,30% | +0,38% |
| Li Lu | 30 | +13,1% | +12,3% | +0,69% | [−2,52; +3,96] | +8,43% | −0,17% |
| Klarman | 13 | +2,9% | +4,1% | −1,00% | [−3,12; +1,18] | −3,87% | −0,48% |
| Soros | 10 | +2,7% | +6,7% | −2,23% | [−6,45; +1,95] | – | −2,23% |
| Dalio | 51 | +7,4% | +13,4% | −1,34% | [−2,27; −0,43] | −1,29% | −1,38% |
| Konsensus (≥3 inwestorów) | 42 | +16,4% | +13,6% | +0,99% | [−1,00; +2,91] | +0,84% | +1,08% |

Werdykt według reguły: **żadna strategia nie daje pewnego zysku ponad SPY**, więc żadna nie trafia do bota.
Najbliżej są Druckenmiller i Konsensus (dodatnie w obu połowach), ale ich przedziały obejmują zero; przy
11 strategiach testowanych naraz taki wynik może być przypadkiem. Kopiowanie Dalio przegrywało z SPY pewnie.

Ograniczenia: część papierów nie ma symbolu ani notowań (głównie spółki wycofane z giełdy), co raczej
zawyża wyniki. Klarman i Soros mają mało kwartałów z wystarczającym pokryciem notowań.
Z kontem XTB w PLN każda nadwyżka spada o ok. 1 pkt proc. na kwartał.

Skrypty: `kopiowanie/pobierz13f.py`, `kopiowanie/symbole.py`, `kopiowanie/test.py`.
