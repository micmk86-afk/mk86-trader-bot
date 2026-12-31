# Laboratorium na papierze: stan na 2026-12-31 00:12 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1131, na zysk: 344, na stratę: 787; pozycji, które były na minusie i zamknęły się na plusie: 319.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 8 | 8 / 0 | +5.075% | +0,52…+9,63% | 2.18 | 99% | 2 | +406 USD |
| H1 przecięcie średnich | 122 | 28 / 94 | -3.533% | -5,74…-1,33% | -3.14 | <1% | 28 | -4393 USD, +83 PLN |
| H2 RSI odbicie | 73 | 14 / 59 | -8.168% | -11,79…-4,54% | -4.42 | <1% | 14 | -2625 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 262 | 95 / 167 | -0.048% | -2,32…+2,23% | -0.04 | 48% | 88 | -3454 USD, -48 EUR, +3377 PLN |
| H4 kup i sprzedaj naraz | 520 | 158 / 362 | -1.857% | -4,21…+0,50% | -1.55 | 6% | 146 | -13175 USD, -897 EUR, +4416 PLN |
| H5 powrót do średniej | 146 | 41 / 105 | -5.398% | -7,40…-3,40% | -5.29 | <1% | 41 | -4230 USD, -732 EUR, -2919 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 451 | 168 / 283 | -0.263% | -0,36…-0,16% | -5.07 | <1% | 158 | -974 USD, -48 EUR, -165 PLN |
| kupno | 229 | 37 / 192 | -1.288% | -1,44…-1,14% | -17.01 | <1% | 31 | -2905 USD, -110 EUR, +66 PLN |
| opcja | 451 | 139 / 312 | -5.187% | -8,38…-1,99% | -3.18 | <1% | 130 | -23592 USD, -2921 EUR, +3119 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 11 | 4 / 7 | +0.001% | -0,12…+0,12% | 0.01 | 50% | 0 | +0 EUR |
| ETF USA | 18 | 1 / 17 | -0.475% | -0,59…-0,36% | -7.9 | <1% | 0 | -85 USD |
| akcje USA | 25 | 4 / 21 | -0.540% | -0,83…-0,25% | -3.65 | <1% | 1 | -135 USD |
| krypto | 142 | 41 / 101 | -0.588% | -0,76…-0,42% | -6.7 | <1% | 13 | -834 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 57 | 9 / 48 | -5.401% | -8,01…-2,79% | -4.06 | <1% | 5 | -3079 EUR |
| ETF USA | 98 | 30 / 68 | -2.826% | -5,76…+0,11% | -1.89 | 3% | 30 | -2770 USD |
| GPW | 173 | 72 / 101 | +1.746% | -5,75…+9,24% | 0.46 | 68% | 60 | +3020 PLN |
| akcje USA | 131 | 33 / 98 | -4.751% | -7,26…-2,24% | -3.71 | <1% | 33 | -6224 USD |
| krypto | 672 | 200 / 472 | -2.750% | -3,41…-2,09% | -8.14 | <1% | 191 | -18477 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 222 | 101 / 121 | -0.053% | -0,20…+0,10% | -0.7 | 24% | 99 | +232 USD, -57 EUR, -293 PLN |
| CFD · wzrost | 229 | 67 / 162 | -0.467% | -0,60…-0,33% | -6.83 | <1% | 59 | -1206 USD, +9 EUR, +128 PLN |
| kupno · wzrost | 229 | 37 / 192 | -1.288% | -1,44…-1,14% | -17.01 | <1% | 31 | -2905 USD, -110 EUR, +66 PLN |
| opcja · spadek | 222 | 82 / 140 | -6.193% | -8,99…-3,40% | -4.34 | <1% | 81 | -1031 USD, -2809 EUR, -9908 PLN |
| opcja · wzrost | 229 | 57 / 172 | -4.213% | -9,90…+1,47% | -1.45 | 7% | 49 | -22561 USD, -112 EUR, +13026 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +6.466% | – | – | – | 2 | +129 USD |
| D3 RSI(2) skrajny · krypto | 6 | 6 / 0 | +4.611% | -0,87…+10,10% | 1.65 | 95% | 0 | +277 USD |
| H1 przecięcie średnich · ETF USA | 13 | 4 / 9 | -1.174% | -11,51…+9,16% | -0.22 | 41% | 4 | -153 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 8 | 2 / 6 | -6.841% | -20,82…+7,13% | -0.96 | 17% | 2 | -547 USD |
| H1 przecięcie średnich · krypto | 96 | 19 / 77 | -3.847% | -5,92…-1,77% | -3.63 | <1% | 19 | -3693 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 9 | 0 / 9 | -10.500% | -19,88…-1,12% | -2.19 | 1% | 0 | -945 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 9 | 2 / 7 | -8.166% | -16,53…+0,20% | -1.91 | 3% | 2 | -735 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.499% | -6,70…-0,30% | -2.14 | 2% | 9 | -945 USD |
| H3 wybicie 20 świec · ETF Europa | 24 | 6 / 18 | -0.199% | -1,79…+1,39% | -0.25 | 40% | 2 | -48 EUR |
| H3 wybicie 20 świec · ETF USA | 16 | 11 / 5 | +3.740% | -2,08…+9,56% | 1.26 | 90% | 11 | +598 USD |
| H3 wybicie 20 świec · GPW | 56 | 30 / 26 | +6.030% | -3,72…+15,78% | 1.21 | 89% | 27 | +3377 PLN |
| H3 wybicie 20 świec · akcje USA | 31 | 10 / 21 | -3.154% | -7,48…+1,17% | -1.43 | 8% | 10 | -978 USD |
| H3 wybicie 20 świec · krypto | 135 | 38 / 97 | -2.278% | -3,36…-1,19% | -4.11 | <1% | 38 | -3075 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 51 | 15 / 36 | -2.839% | -6,77…+1,09% | -1.42 | 8% | 15 | -1448 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.968% | -9,30…+21,24% | 0.77 | 78% | 24 | +4416 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 67 | 16 / 51 | -4.318% | -8,09…-0,55% | -2.24 | 1% | 16 | -2893 USD |
| H4 kup i sprzedaj naraz · krypto | 313 | 91 / 222 | -2.822% | -3,87…-1,78% | -5.29 | <1% | 88 | -8834 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 9 | 0 / 9 | -9.139% | -17,65…-0,63% | -2.11 | 2% | 0 | -823 USD |
| H5 powrót do średniej · GPW | 22 | 3 / 19 | -13.270% | -22,25…-4,29% | -2.9 | <1% | 3 | -2919 PLN |
| H5 powrót do średniej · akcje USA | 14 | 1 / 13 | -8.573% | -15,14…-2,01% | -2.56 | <1% | 1 | -1200 USD |
| H5 powrót do średniej · krypto | 95 | 37 / 58 | -2.323% | -3,83…-0,82% | -3.03 | <1% | 37 | -2207 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 65 | 27 / 38 | +8.943% | -10,11…+27,99% | 0.92 | 82% | 24 | -682 USD, +6495 PLN |
| panika | 217 | 53 / 164 | -4.000% | -5,19…-2,81% | -6.6 | <1% | 48 | -4694 USD, -3079 EUR, -906 PLN |
| trend spadkowy | 782 | 248 / 534 | -2.659% | -3,49…-1,83% | -6.27 | <1% | 231 | -19894 USD, -896 PLN |
| trend wzrostowy | 67 | 16 / 51 | -5.781% | -9,54…-2,02% | -3.01 | <1% | 16 | -2201 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · trend spadkowy | 8 | 8 / 0 | +5.075% | +0,52…+9,63% | 2.18 | 99% | 2 | +406 USD |
| H1 przecięcie średnich · boczny | 2 | 0 / 2 | -10.237% | – | – | – | 0 | -205 USD |
| H1 przecięcie średnich · panika | 20 | 5 / 15 | -3.598% | -7,74…+0,55% | -1.7 | 4% | 5 | -720 USD |
| H1 przecięcie średnich · trend spadkowy | 94 | 21 / 73 | -3.308% | -5,81…-0,81% | -2.59 | <1% | 21 | -3193 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 6 | 2 / 4 | -4.607% | -22,18…+12,96% | -0.51 | 31% | 2 | -276 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.880% | -16,67…-5,09% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 49 | 11 / 38 | -7.181% | -10,56…-3,80% | -4.17 | <1% | 11 | -2090 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 5 | 1 / 4 | -6.087% | -14,94…+2,77% | -1.35 | 9% | 1 | -304 USD |
| H3 wybicie 20 świec · boczny | 20 | 11 / 9 | +12.236% | -13,88…+38,35% | 0.92 | 82% | 11 | +5 USD, +2442 PLN |
| H3 wybicie 20 świec · panika | 60 | 15 / 45 | -1.733% | -3,27…-0,20% | -2.22 | 1% | 11 | -466 USD, -48 EUR, -526 PLN |
| H3 wybicie 20 świec · trend spadkowy | 169 | 67 / 102 | -0.512% | -2,01…+0,98% | -0.67 | 25% | 64 | -2465 USD, +1599 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 13 | 2 / 11 | -5.128% | -12,75…+2,50% | -1.32 | 9% | 2 | -529 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 33 | 12 / 21 | +15.379% | -17,75…+48,51% | 0.91 | 82% | 9 | -482 USD, +5557 PLN |
| H4 kup i sprzedaj naraz · panika | 96 | 28 / 68 | -3.774% | -5,61…-1,94% | -4.02 | <1% | 27 | -2555 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 354 | 108 / 246 | -2.476% | -3,81…-1,14% | -3.64 | <1% | 100 | -9330 USD, +564 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 37 | 10 / 27 | -6.329% | -11,88…-0,78% | -2.23 | 1% | 10 | -807 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 26 | 5 / 21 | -6.403% | -10,12…-2,69% | -3.38 | <1% | 5 | -722 USD, -732 EUR, -210 PLN |
| H5 powrót do średniej · trend spadkowy | 108 | 33 / 75 | -4.570% | -6,52…-2,62% | -4.6 | <1% | 33 | -3223 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 6 | 1 / 5 | -4.729% | -11,98…+2,52% | -1.28 | 10% | 1 | -284 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 105 | 0 / 105 | -5.450% | -6,72…-4,18% | -8.42 | <1% | 0 | -4441 USD, -643 EUR, -638 PLN |
| koszty | 125 | 0 / 125 | -2.106% | -2,58…-1,63% | -8.62 | <1% | 0 | -2142 USD, -348 EUR, -143 PLN |
| stop | 535 | 0 / 535 | -9.727% | -10,79…-8,66% | -17.89 | <1% | 0 | -36010 USD, -2369 EUR, -13659 PLN |
| sygnał | 22 | 0 / 22 | -6.417% | -9,26…-3,57% | -4.42 | <1% | 0 | -1219 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 131 | 33 / 98 | -4.751% | -7,26…-2,24% | -3.71 | <1% | 33 | -6224 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 42 | +0.063 pkt % | 0.22 | nie |
| H1 przecięcie średnich | kupno | 18 | -0.375 pkt % | -1.12 | nie |
| H1 przecięcie średnich | opcja | 42 | -0.247 pkt % | -0.08 | nie |
| H2 RSI odbicie | CFD | 22 | +0.052 pkt % | 0.21 | nie |
| H2 RSI odbicie | kupno | 12 | -0.273 pkt % | -0.75 | nie |
| H2 RSI odbicie | opcja | 22 | +2.010 pkt % | 0.46 | nie |
| H3 wybicie 20 świec | CFD | 88 | +0.129 pkt % | 1.14 | nie |
| H3 wybicie 20 świec | kupno | 45 | +0.013 pkt % | 0.08 | nie |
| H3 wybicie 20 świec | opcja | 88 | +6.191 pkt % | 1.74 | nie |
| H4 kup i sprzedaj naraz | CFD | 169 | +0.082 pkt % | 0.71 | nie |
| H4 kup i sprzedaj naraz | kupno | 92 | -0.019 pkt % | -0.15 | nie |
| H4 kup i sprzedaj naraz | opcja | 169 | +2.719 pkt % | 1.06 | nie |
| H5 powrót do średniej | CFD | 49 | +0.050 pkt % | 0.26 | nie |
| H5 powrót do średniej | kupno | 25 | -0.320 pkt % | -1.27 | nie |
| H5 powrót do średniej | opcja | 49 | +0.560 pkt % | 0.28 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **pomógł** (ale nie bije losowania)
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **pomógł** (ale nie bije losowania)
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **zaszkodził**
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
| BTC-USD | kupno | wzrost | 49864.1797 | 48285.0 | -3.37% (-34 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48285.0 | -3.59% (-36 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48285.0 | +2.75% (+27 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1560.3101 | -1.93% (-19 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1560.3101 | -2.15% (-22 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1560.3101 | +1.31% (+13 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 58.86 | -4.18% (-42 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 58.86 | -4.40% (-44 USD) |
| SOL-USD | CFD | spadek | 61.3 | 58.86 | +3.56% (+36 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7428 | -9.43% (-94 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7428 | -9.65% (-96 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7428 | +8.81% (+88 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 455.78 | -2.64% (-26 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 455.78 | -2.86% (-29 USD) |
| BNB-USD | CFD | spadek | 467.17 | 455.78 | +2.02% (+20 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0458 | -9.06% (-91 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0458 | -9.28% (-93 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0458 | +8.43% (+84 USD) |
| AAPL | kupno | wzrost | 346.89 | 339.98 | -2.09% (-21 USD) |
| AAPL | CFD | wzrost | 346.89 | 339.98 | -2.15% (-21 USD) |
| AAPL | CFD | spadek | 346.89 | 339.98 | +1.84% (+18 USD) |
| MSFT | kupno | wzrost | 465.9225 | 462.17 | -0.91% (-9 USD) |
| MSFT | CFD | wzrost | 465.9225 | 462.17 | -0.96% (-10 USD) |
| MSFT | CFD | spadek | 465.9225 | 462.17 | +0.65% (+6 USD) |
| NVDA | kupno | wzrost | 138.655 | 136.67 | -1.53% (-15 USD) |
| NVDA | CFD | wzrost | 138.655 | 136.67 | -1.59% (-16 USD) |
| NVDA | CFD | spadek | 138.655 | 136.67 | +1.27% (+13 USD) |
| AMZN | kupno | wzrost | 272.18 | 271.84 | -0.22% (-2 USD) |
| AMZN | CFD | wzrost | 272.18 | 271.84 | -0.28% (-3 USD) |
| AMZN | CFD | spadek | 272.18 | 271.84 | -0.03% (-0 USD) |
| TSLA | kupno | wzrost | 388.907 | 387.54 | -0.45% (-5 USD) |
| TSLA | CFD | wzrost | 388.907 | 387.54 | -0.51% (-5 USD) |
| TSLA | CFD | spadek | 388.907 | 387.54 | +0.19% (+2 USD) |
| META | kupno | wzrost | 726.67 | 705.19 | -3.06% (-31 USD) |
| META | CFD | wzrost | 726.67 | 705.19 | -3.11% (-31 USD) |
| META | CFD | spadek | 726.67 | 705.19 | +2.80% (+28 USD) |
| JPM | kupno | wzrost | 310.37 | 308.22 | -0.79% (-8 USD) |
| JPM | CFD | wzrost | 310.37 | 308.22 | -0.85% (-8 USD) |
| JPM | CFD | spadek | 310.37 | 308.22 | +0.54% (+5 USD) |
| XOM | kupno | wzrost | 161.56 | 161.81 | +0.05% (+1 USD) |
| XOM | CFD | wzrost | 161.56 | 161.81 | -0.00% (-0 USD) |
| XOM | CFD | spadek | 161.56 | 161.81 | -0.31% (-3 USD) |
| SPY | kupno | wzrost | 736.57 | 729.61 | -1.04% (-10 USD) |
| SPY | CFD | wzrost | 736.57 | 729.61 | -1.06% (-11 USD) |
| SPY | CFD | spadek | 736.57 | 729.61 | +0.83% (+8 USD) |
| QQQ | kupno | wzrost | 676.042 | 669.63 | -1.05% (-10 USD) |
| QQQ | CFD | wzrost | 676.042 | 669.63 | -1.07% (-11 USD) |
| QQQ | CFD | spadek | 676.042 | 669.63 | +0.83% (+8 USD) |
| IWM | kupno | wzrost | 267.23 | 262.45 | -1.89% (-19 USD) |
| IWM | CFD | wzrost | 267.23 | 262.45 | -1.91% (-19 USD) |
| IWM | CFD | spadek | 267.23 | 262.45 | +1.67% (+17 USD) |
| GLD | kupno | wzrost | 328.95 | 322.23 | -2.14% (-21 USD) |
| GLD | CFD | wzrost | 328.95 | 322.23 | -2.16% (-22 USD) |
| GLD | CFD | spadek | 328.95 | 322.23 | +1.93% (+19 USD) |
| TLT | kupno | wzrost | 79.748 | 79.17 | -0.82% (-8 USD) |
| TLT | CFD | wzrost | 79.748 | 79.17 | -0.84% (-8 USD) |
| TLT | CFD | spadek | 79.748 | 79.17 | +0.61% (+6 USD) |
| EEM | kupno | wzrost | 56.26 | 56.37 | +0.10% (+1 USD) |
| EEM | CFD | wzrost | 56.26 | 56.37 | +0.08% (+1 USD) |
| EEM | CFD | spadek | 56.26 | 56.37 | -0.31% (-3 USD) |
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
- Suma długich w USD: -554
- Suma długich w EUR: +17
- Suma długich w PLN: +71

To nie jest porada inwestycyjna.