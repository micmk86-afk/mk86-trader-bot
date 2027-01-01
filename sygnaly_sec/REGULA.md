# Trzy nowe sygnały z SEC na debiutach (reguła PRZED liczeniem, 1.01.2027)

Prośba: „wykonaj (testy 1–3) i pod koniec pokaż, jaką mamy sprawność”. Informacja, nie porada inwestycyjna.
Próba: debiuty z USA z debiuty5/tabela.csv (726, 2022–2026), ceny Yahoo, indeks SPY. Dane od 2024 w sejfie (otwarcie raz).
Próg: |t| > 2,9 (Bonferroni dla 3 testów, jak w rejestrze).

## T1 – koniec zakazu sprzedaży (lock-up, 180 dni kalendarzowych)
Zwrot spółki od dnia 170 do dnia 190 po debiucie (zamknięcia najbliższych sesji) minus zwrot SPY w tym samym okresie.
Spółki z notowaniami obejmującymi dzień 190. Test t jednej próby: czy średnia różnica ≠ 0. Przechodzi przy t < −2,9 (ostrzeżenie)
albo t > 2,9 (opis). Dla porządku: trafność = odsetek spółek, które w tym oknie wypadły gorzej od SPY.

## T2 – zakupy akcji przez osoby z firmy (formularz 4, kod transakcji P)
Zdarzenie: co najmniej jeden formularz 4 z transakcją „P” (zakup na rynku) złożony w ciągu 365 dni od debiutu.
## T3 – scalenie akcji (reverse split) w ciągu 365 dni od debiutu (zdarzenia „split” z Yahoo ze stosunkiem < 1)
## T3b (opis, bez testu) – „going concern” w pierwszym raporcie rocznym (10-K/20-F) złożonym w ciągu 365 dni

Dla T2 i T3: wynik od sesji 300 (ok. 14 miesięcy – zdarzenie jest już znane) do 31.12.2026 wobec SPY, po kosztach 0,6%/str.;
spółki z co najmniej 350 sesjami. Test t Welcha: grupa ze zdarzeniem kontra bez. T2 przechodzi przy t > 2,9 (sygnał plusa),
T3 przy t < −2,9 (ostrzeżenie).

## Sprawność (pokazana na końcu)
Dla każdego sygnału, który przeszedł: odsetek spółek ze zdarzeniem, które potem wypadły gorzej (ostrzeżenie) albo lepiej
(sygnał plusa) od indeksu. To samo dla wcześniejszych ostrzeżeń (emisje, ostrzeżenia giełdy). Sprawność ostrzeżenia ≠ zysk.
Wpięcie do bota tylko sygnałów, które przeszły.
