# Debiuty giełdowe 2025–2026 – reguła zapisana PRZED liczeniem (1.01.2027)

Prośba: „przeanalizuj handel giełdowy: co weszło w ciągu 2 lat na giełdę, pokaż wyniki wszystkich tych spółek oraz straty”.
Tylko historia, bez zleceń. Informacja, nie porada inwestycyjna.

## Które spółki
- **USA:** spółki, które złożyły do SEC prospekt ostateczny 424B4 (IPO) między X.2024 a XII.2026 (indeksy EDGAR),
  mają dziś ticker w SEC (company_tickers.json) i pierwszy dzień notowań w Yahoo między 1.01.2025 a 31.12.2026.
  Bez SPAC-ów (SIC 6770 „blank checks” albo nazwa z „Acquisition”) – to puste spółki po 10 USD, zafałszowałyby wynik.
- **GPW:** spółki z listy rynku głównego (gpw/spolki.json, stan 25.12.2026) z pierwszym dniem notowań w Yahoo w latach 2025–2026.
- Ograniczenie: spółki już wycofane z giełdy mogą nie mieć dziś tickera – wynik jest przez to raczej **zawyżony**.

## Co liczę dla każdej spółki
- Cena: zamknięcie pierwszego dnia notowań (cena z oferty nie jest w Yahoo; zwykły inwestor kupuje zwykle po debiucie).
- Wynik do 31.12.2026, największy spadek od szczytu, wynik indeksu w tym samym czasie
  (USA: SPY; GPW: ETFBW20TR), różnica spółka − indeks.

## Dwie strategie „na papierze” (1000 zł na spółkę, koszty z koszty.py: USA 0,6%/str., GPW 0,1%/str.)
- **A:** kup na zamknięciu pierwszego dnia, trzymaj do 31.12.2026.
- **B:** kup 21 sesji po debiucie (po opadnięciu emocji), trzymaj do 31.12.2026. Tylko spółki z co najmniej 22 sesjami.
- Miara: średnia różnica wobec indeksu (po kosztach), t-statystyka; 4 testy (2 rynki × 2 strategie), próg t > 2,9 (Bonferroni);
  werdykt „nie da się rozstrzygnąć” z moc.py.
- Podaję też: ile spółek jest na plusie, ile poniżej ceny z pierwszego dnia, medianę (średnią ciągną w górę pojedyncze hity).

Oczekiwanie przed liczeniem (literatura: Ritter, „long-run IPO underperformance”): debiuty średnio słabsze od rynku,
mediana ujemna, kilka dużych wygranych. Wyniki w WYNIKI.md i pełna tabela w tabela.csv, bez względu na wynik.
