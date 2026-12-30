# Laboratorium na papierze: stan na 2026-12-30 17:20 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1034, na zysk: 308, na stratę: 726; pozycji, które były na minusie i zamknęły się na plusie: 289.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 9 | 6 / 3 | +0.900% | -1,91…+3,71% | 0.63 | 74% | 6 | +170 USD, -89 PLN |
| H1 przecięcie średnich | 109 | 28 / 81 | -2.709% | -5,04…-0,38% | -2.28 | 1% | 28 | -3035 USD, +83 PLN |
| H2 RSI odbicie | 67 | 14 / 53 | -8.064% | -11,93…-4,20% | -4.09 | <1% | 14 | -2065 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 234 | 79 / 155 | +0.388% | -2,01…+2,78% | 0.32 | 63% | 72 | -2910 USD, -48 EUR, +3866 PLN |
| H4 kup i sprzedaj naraz | 483 | 141 / 342 | -2.095% | -4,60…+0,41% | -1.64 | 5% | 129 | -13642 USD, -897 EUR, +4419 PLN |
| H5 powrót do średniej | 132 | 40 / 92 | -5.232% | -7,39…-3,08% | -4.76 | <1% | 40 | -3255 USD, -732 EUR, -2919 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 412 | 149 / 263 | -0.262% | -0,37…-0,16% | -4.87 | <1% | 141 | -866 USD, -48 EUR, -166 PLN |
| kupno | 210 | 36 / 174 | -1.227% | -1,38…-1,07% | -15.7 | <1% | 32 | -2533 USD, -110 EUR, +66 PLN |
| opcja | 412 | 123 / 289 | -5.033% | -8,45…-1,62% | -2.89 | <1% | 116 | -21337 USD, -2921 EUR, +3522 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 11 | 4 / 7 | +0.001% | -0,12…+0,12% | 0.01 | 50% | 0 | +0 EUR |
| ETF USA | 15 | 1 / 14 | -0.454% | -0,59…-0,32% | -6.46 | <1% | 0 | -68 USD |
| akcje USA | 17 | 4 / 13 | -0.237% | -0,56…+0,09% | -1.41 | 8% | 1 | -40 USD |
| krypto | 134 | 40 / 94 | -0.571% | -0,74…-0,40% | -6.61 | <1% | 14 | -764 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 57 | 9 / 48 | -5.401% | -8,01…-2,79% | -4.06 | <1% | 5 | -3079 EUR |
| ETF USA | 73 | 15 / 58 | -4.691% | -7,94…-1,45% | -2.83 | <1% | 15 | -3425 USD |
| GPW | 177 | 73 / 104 | +1.934% | -5,35…+9,21% | 0.52 | 70% | 61 | +3422 PLN |
| akcje USA | 85 | 21 / 64 | -4.979% | -8,07…-1,89% | -3.15 | <1% | 21 | -4232 USD |
| krypto | 642 | 190 / 452 | -2.660% | -3,33…-1,99% | -7.8 | <1% | 187 | -17079 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 202 | 83 / 119 | -0.100% | -0,26…+0,06% | -1.24 | 11% | 81 | +149 USD, -57 EUR, -294 PLN |
| CFD · wzrost | 210 | 66 / 144 | -0.418% | -0,56…-0,28% | -5.95 | <1% | 60 | -1015 USD, +9 EUR, +128 PLN |
| kupno · wzrost | 210 | 36 / 174 | -1.227% | -1,38…-1,07% | -15.7 | <1% | 32 | -2533 USD, -110 EUR, +66 PLN |
| opcja · spadek | 202 | 67 / 135 | -7.678% | -10,51…-4,85% | -5.32 | <1% | 66 | -2705 USD, -2809 EUR, -9996 PLN |
| opcja · wzrost | 210 | 56 / 154 | -2.489% | -8,61…+3,63% | -0.8 | 21% | 50 | -18633 USD, -112 EUR, +13517 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 1 / 3 | -2.221% | -5,43…+0,99% | -1.36 | 9% | 1 | -89 PLN |
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +4.160% | – | – | – | 2 | +83 USD |
| D3 RSI(2) skrajny · krypto | 3 | 3 / 0 | +2.889% | -0,62…+6,40% | 1.61 | 95% | 3 | +87 USD |
| H1 przecięcie średnich · ETF USA | 13 | 4 / 9 | -1.172% | -11,51…+9,17% | -0.22 | 41% | 4 | -152 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 4 | 2 / 2 | -1.011% | -26,41…+24,39% | -0.08 | 47% | 2 | -40 USD |
| H1 przecięcie średnich · krypto | 87 | 19 / 68 | -3.267% | -5,43…-1,10% | -2.95 | <1% | 19 | -2842 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 6 | 0 / 6 | -10.910% | -23,35…+1,53% | -1.72 | 4% | 0 | -655 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 6 | 2 / 4 | -7.729% | -18,88…+3,42% | -1.36 | 9% | 2 | -464 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.506% | -6,70…-0,31% | -2.15 | 2% | 9 | -947 USD |
| H3 wybicie 20 świec · ETF Europa | 24 | 6 / 18 | -0.199% | -1,79…+1,39% | -0.25 | 40% | 2 | -48 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 56 | 30 / 26 | +6.903% | -2,44…+16,25% | 1.45 | 93% | 27 | +3866 PLN |
| H3 wybicie 20 świec · akcje USA | 16 | 4 / 12 | -1.331% | -6,88…+4,22% | -0.47 | 32% | 4 | -213 USD |
| H3 wybicie 20 świec · krypto | 132 | 37 / 95 | -2.066% | -3,16…-0,97% | -3.71 | <1% | 37 | -2727 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 45 | 9 / 36 | -5.075% | -8,74…-1,41% | -2.71 | <1% | 9 | -2284 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.972% | -9,30…+21,24% | 0.77 | 78% | 24 | +4419 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 49 | 10 / 39 | -5.888% | -10,06…-1,72% | -2.77 | <1% | 10 | -2885 USD |
| H4 kup i sprzedaj naraz · krypto | 300 | 86 / 214 | -2.824% | -3,88…-1,77% | -5.24 | <1% | 83 | -8473 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 3 | 0 / 3 | -12.138% | -34,17…+9,90% | -1.08 | 14% | 0 | -364 USD |
| H5 powrót do średniej · GPW | 22 | 3 / 19 | -13.270% | -22,25…-4,29% | -2.9 | <1% | 3 | -2919 PLN |
| H5 powrót do średniej · akcje USA | 8 | 1 / 7 | -8.917% | -19,25…+1,42% | -1.69 | 5% | 1 | -713 USD |
| H5 powrót do średniej · krypto | 93 | 36 / 57 | -2.341% | -3,88…-0,81% | -2.99 | <1% | 36 | -2177 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 66 | 23 / 43 | +8.648% | -9,99…+27,29% | 0.91 | 82% | 20 | -664 USD, +6372 PLN |
| panika | 191 | 45 / 146 | -4.129% | -5,42…-2,84% | -6.29 | <1% | 40 | -3901 USD, -3079 EUR, -906 PLN |
| trend spadkowy | 729 | 228 / 501 | -2.624% | -3,46…-1,79% | -6.16 | <1% | 217 | -18760 USD, -371 PLN |
| trend wzrostowy | 48 | 12 / 36 | -6.422% | -10,76…-2,08% | -2.9 | <1% | 12 | -1410 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 7 | 6 / 1 | +2.186% | -0,41…+4,78% | 1.65 | 95% | 6 | +170 USD, -17 PLN |
| H1 przecięcie średnich · boczny | 2 | 0 / 2 | -10.237% | – | – | – | 0 | -205 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.171% | -7,88…+1,54% | -1.32 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 86 | 21 / 65 | -2.521% | -5,10…+0,06% | -1.91 | 3% | 21 | -2251 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 4 | 2 / 2 | -1.011% | -26,41…+24,39% | -0.08 | 47% | 2 | -40 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.883% | -16,67…-5,10% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 46 | 11 / 35 | -7.021% | -10,50…-3,54% | -3.96 | <1% | 11 | -1801 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 21 | 9 / 12 | +12.666% | -11,18…+36,52% | 1.04 | 85% | 9 | +2660 PLN |
| H3 wybicie 20 świec · panika | 53 | 11 / 42 | -1.772% | -3,39…-0,15% | -2.15 | 2% | 7 | -366 USD, -48 EUR, -526 PLN |
| H3 wybicie 20 świec · trend spadkowy | 151 | 57 / 94 | -0.406% | -1,84…+1,02% | -0.56 | 29% | 54 | -2482 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 9 | 2 / 7 | -2.218% | -11,60…+7,17% | -0.46 | 32% | 2 | -62 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 31 | 10 / 21 | +15.577% | -19,73…+50,88% | 0.86 | 81% | 7 | -460 USD, +5289 PLN |
| H4 kup i sprzedaj naraz · panika | 88 | 25 / 63 | -4.030% | -5,95…-2,11% | -4.12 | <1% | 24 | -2479 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 334 | 100 / 234 | -2.579% | -3,92…-1,24% | -3.78 | <1% | 92 | -9450 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 30 | 6 / 24 | -9.291% | -14,74…-3,84% | -3.34 | <1% | 6 | -1253 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 18 | 4 / 14 | -6.827% | -11,74…-1,91% | -2.72 | <1% | 4 | -287 USD, -732 EUR, -210 PLN |
| H5 powrót do średniej · trend spadkowy | 105 | 33 / 72 | -4.437% | -6,40…-2,47% | -4.42 | <1% | 33 | -2946 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 104 | 0 / 104 | -5.441% | -6,71…-4,17% | -8.39 | <1% | 0 | -4378 USD, -643 EUR, -638 PLN |
| koszty | 126 | 0 / 126 | -2.128% | -2,61…-1,65% | -8.67 | <1% | 0 | -2101 USD, -348 EUR, -233 PLN |
| stop | 477 | 0 / 477 | -9.650% | -10,77…-8,54% | -16.96 | <1% | 0 | -30492 USD, -2369 EUR, -13168 PLN |
| sygnał | 19 | 0 / 19 | -5.880% | -8,86…-2,90% | -3.86 | <1% | 0 | -924 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 85 | 21 / 64 | -4.979% | -8,07…-1,89% | -3.15 | <1% | 21 | -4232 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 39 | +0.160 pkt % | 0.52 | nie |
| H1 przecięcie średnich | kupno | 16 | -0.304 pkt % | -0.85 | nie |
| H1 przecięcie średnich | opcja | 39 | +1.873 pkt % | 0.56 | nie |
| H2 RSI odbicie | CFD | 21 | +0.056 pkt % | 0.22 | nie |
| H2 RSI odbicie | kupno | 11 | -0.292 pkt % | -0.74 | nie |
| H2 RSI odbicie | opcja | 21 | +1.892 pkt % | 0.41 | nie |
| H3 wybicie 20 świec | CFD | 82 | +0.201 pkt % | 1.61 | nie |
| H3 wybicie 20 świec | kupno | 45 | +0.046 pkt % | 0.3 | nie |
| H3 wybicie 20 świec | opcja | 82 | +7.354 pkt % | 1.94 | nie |
| H4 kup i sprzedaj naraz | CFD | 157 | +0.170 pkt % | 1.45 | nie |
| H4 kup i sprzedaj naraz | kupno | 86 | +0.086 pkt % | 0.63 | nie |
| H4 kup i sprzedaj naraz | opcja | 157 | +3.968 pkt % | 1.46 | nie |
| H5 powrót do średniej | CFD | 46 | +0.099 pkt % | 0.46 | nie |
| H5 powrót do średniej | kupno | 22 | -0.265 pkt % | -0.88 | nie |
| H5 powrót do średniej | opcja | 46 | +0.860 pkt % | 0.38 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **bez znaczenia**
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **bez znaczenia**
- H2 RSI odbicie | CFD: **zaszkodził**
- H2 RSI odbicie | kupno: **zaszkodził**
- H2 RSI odbicie | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | kupno: **zaszkodził**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **zaszkodził**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 48633.5195 | -2.66% (-27 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 48633.5195 | -2.88% (-29 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 48633.5195 | +2.04% (+20 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1569.22 | -1.36% (-14 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1569.22 | -1.58% (-16 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1569.22 | +0.74% (+7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.46 | -3.20% (-32 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.46 | -3.42% (-34 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.46 | +2.58% (+26 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7462 | -9.00% (-90 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7462 | -9.22% (-92 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7462 | +8.38% (+84 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 458.54 | -2.10% (-21 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 458.54 | -2.32% (-23 USD) |
| BNB-USD | CFD | spadek | 467.44 | 458.54 | +1.49% (+15 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0463 | -8.14% (-81 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0463 | -8.36% (-84 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0463 | +7.52% (+75 USD) |
| AAPL | kupno | wzrost | 346.89 | 339.91 | -2.11% (-21 USD) |
| AAPL | CFD | wzrost | 346.89 | 339.91 | -2.16% (-22 USD) |
| AAPL | CFD | spadek | 346.89 | 339.91 | +1.86% (+19 USD) |
| MSFT | kupno | wzrost | 465.9225 | 462.76 | -0.78% (-8 USD) |
| MSFT | CFD | wzrost | 465.9225 | 462.76 | -0.83% (-8 USD) |
| MSFT | CFD | spadek | 465.9225 | 462.76 | +0.53% (+5 USD) |
| NVDA | kupno | wzrost | 137.878 | 137.094 | -0.67% (-7 USD) |
| NVDA | CFD | wzrost | 137.878 | 137.094 | -0.72% (-7 USD) |
| NVDA | CFD | spadek | 137.878 | 137.094 | +0.42% (+4 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.015 | +0.21% (+2 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.015 | +0.16% (+2 USD) |
| AMZN | CFD | spadek | 272.18 | 273.015 | -0.46% (-5 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.93 | -1.12% (-11 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.93 | -1.17% (-12 USD) |
| TSLA | CFD | spadek | 388.907 | 384.93 | +0.87% (+9 USD) |
| META | kupno | wzrost | 726.67 | 708.58 | -2.59% (-26 USD) |
| META | CFD | wzrost | 726.67 | 708.58 | -2.64% (-26 USD) |
| META | CFD | spadek | 726.67 | 708.58 | +2.34% (+23 USD) |
| JPM | kupno | wzrost | 310.37 | 308.8164 | -0.60% (-6 USD) |
| JPM | CFD | wzrost | 310.37 | 308.8164 | -0.65% (-7 USD) |
| JPM | CFD | spadek | 310.37 | 308.8164 | +0.35% (+4 USD) |
| XOM | kupno | wzrost | 161.3 | 162.08 | +0.38% (+4 USD) |
| XOM | CFD | wzrost | 161.3 | 162.08 | +0.33% (+3 USD) |
| XOM | CFD | spadek | 161.3 | 162.08 | -0.63% (-6 USD) |
| SPY | kupno | wzrost | 736.55 | 731.9 | -0.73% (-7 USD) |
| SPY | CFD | wzrost | 736.55 | 731.9 | -0.74% (-7 USD) |
| SPY | CFD | spadek | 736.55 | 731.9 | +0.52% (+5 USD) |
| QQQ | kupno | wzrost | 676.042 | 671.25 | -0.81% (-8 USD) |
| QQQ | CFD | wzrost | 676.042 | 671.25 | -0.82% (-8 USD) |
| QQQ | CFD | spadek | 676.042 | 671.25 | +0.60% (+6 USD) |
| IWM | kupno | wzrost | 267.23 | 263.16 | -1.62% (-16 USD) |
| IWM | CFD | wzrost | 267.23 | 263.16 | -1.63% (-16 USD) |
| IWM | CFD | spadek | 267.23 | 263.16 | +1.41% (+14 USD) |
| GLD | kupno | wzrost | 328.95 | 322.695 | -2.00% (-20 USD) |
| GLD | CFD | wzrost | 328.95 | 322.695 | -2.01% (-20 USD) |
| GLD | CFD | spadek | 328.95 | 322.695 | +1.79% (+18 USD) |
| TLT | kupno | wzrost | 79.748 | 79.28 | -0.69% (-7 USD) |
| TLT | CFD | wzrost | 79.748 | 79.28 | -0.70% (-7 USD) |
| TLT | CFD | spadek | 79.748 | 79.28 | +0.48% (+5 USD) |
| EEM | kupno | wzrost | 56.26 | 56.455 | +0.25% (+2 USD) |
| EEM | CFD | wzrost | 56.26 | 56.455 | +0.24% (+2 USD) |
| EEM | CFD | spadek | 56.26 | 56.455 | -0.46% (-5 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 173.14 | +1.02% (+10 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 173.14 | +1.06% (+11 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 173.14 | -1.37% (-14 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.385 | +0.81% (+8 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.385 | +0.86% (+9 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.385 | -1.17% (-12 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 755.94 | +0.79% (+8 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 755.94 | +0.83% (+8 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 755.94 | -1.14% (-11 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.3 | +2.74% (+27 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.3 | +2.88% (+29 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.3 | -3.40% (-34 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 131.42 | +4.52% (+45 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 131.42 | +4.66% (+47 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 131.42 | -5.18% (-52 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 68.8 | +1.38% (+14 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 68.8 | +1.52% (+15 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 68.8 | -2.03% (-20 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.1 | +1.76% (+18 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.1 | +1.90% (+19 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.1 | -2.42% (-24 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 304.8 | -1.89% (-19 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 304.8 | -1.75% (-17 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 304.8 | +1.23% (+12 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.65 | -0.07% (-1 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.65 | +0.07% (+1 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.65 | -0.59% (-6 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32920.0 | +1.08% (+11 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32920.0 | +1.22% (+12 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32920.0 | -1.74% (-17 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.55 | +0.16% (+2 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.55 | +0.30% (+3 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.55 | -0.82% (-8 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.78 | +2.11% (+21 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.78 | +2.25% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.78 | -2.77% (-28 PLN) |
- Suma długich w USD: -481
- Suma długich w EUR: +17
- Suma długich w PLN: +71

To nie jest porada inwestycyjna.