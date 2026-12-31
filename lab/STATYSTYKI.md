# Laboratorium na papierze: stan na 2026-12-31 06:51 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 1197, na zysk: 373, na stratę: 824; pozycji, które były na minusie i zamknęły się na plusie: 339.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 11 | 10 / 1 | +7.883% | +0,77…+15,00% | 2.17 | 98% | 4 | +867 USD |
| H1 przecięcie średnich | 138 | 34 / 104 | -3.406% | -5,47…-1,34% | -3.23 | <1% | 31 | -4784 USD, +83 PLN |
| H2 RSI odbicie | 77 | 14 / 63 | -8.246% | -11,71…-4,79% | -4.67 | <1% | 14 | -3012 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 280 | 107 / 173 | +0.213% | -1,97…+2,39% | 0.19 | 58% | 94 | -2733 USD, -48 EUR, +3377 PLN |
| H4 kup i sprzedaj naraz | 536 | 164 / 372 | -1.870% | -4,16…+0,42% | -1.6 | 5% | 152 | -13541 USD, -897 EUR, +4416 PLN |
| H5 powrót do średniej | 155 | 44 / 111 | -5.324% | -7,27…-3,38% | -5.36 | <1% | 44 | -4601 USD, -732 EUR, -2919 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 479 | 178 / 301 | -0.253% | -0,36…-0,15% | -4.64 | <1% | 165 | -997 USD, -48 EUR, -165 PLN |
| kupno | 239 | 47 / 192 | -1.162% | -1,33…-1,00% | -13.78 | <1% | 38 | -2735 USD, -110 EUR, +66 PLN |
| opcja | 479 | 148 / 331 | -4.984% | -8,03…-1,94% | -3.21 | <1% | 136 | -24071 USD, -2921 EUR, +3119 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 11 | 4 / 7 | +0.001% | -0,12…+0,12% | 0.01 | 50% | 0 | +0 EUR |
| ETF USA | 18 | 1 / 17 | -0.475% | -0,59…-0,36% | -7.9 | <1% | 0 | -85 USD |
| akcje USA | 25 | 4 / 21 | -0.540% | -0,83…-0,25% | -3.65 | <1% | 1 | -135 USD |
| krypto | 152 | 51 / 101 | -0.371% | -0,59…-0,16% | -3.39 | <1% | 20 | -564 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 57 | 9 / 48 | -5.401% | -8,01…-2,79% | -4.06 | <1% | 5 | -3079 EUR |
| ETF USA | 98 | 30 / 68 | -2.826% | -5,76…+0,11% | -1.89 | 3% | 30 | -2770 USD |
| GPW | 173 | 72 / 101 | +1.746% | -5,75…+9,24% | 0.46 | 68% | 60 | +3020 PLN |
| akcje USA | 131 | 33 / 98 | -4.751% | -7,26…-2,24% | -3.71 | <1% | 33 | -6224 USD |
| krypto | 738 | 229 / 509 | -2.549% | -3,23…-1,87% | -7.34 | <1% | 211 | -18809 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 240 | 101 / 139 | -0.167% | -0,31…-0,02% | -2.22 | 1% | 99 | -50 USD, -57 EUR, -293 PLN |
| CFD · wzrost | 239 | 77 / 162 | -0.339% | -0,49…-0,18% | -4.3 | <1% | 66 | -947 USD, +9 EUR, +128 PLN |
| kupno · wzrost | 239 | 47 / 192 | -1.162% | -1,33…-1,00% | -13.78 | <1% | 38 | -2735 USD, -110 EUR, +66 PLN |
| opcja · spadek | 240 | 82 / 158 | -7.045% | -9,66…-4,43% | -5.29 | <1% | 81 | -4192 USD, -2809 EUR, -9908 PLN |
| opcja · wzrost | 239 | 66 / 173 | -2.914% | -8,42…+2,60% | -1.04 | 15% | 55 | -19879 USD, -112 EUR, +13026 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +6.466% | – | – | – | 2 | +129 USD |
| D3 RSI(2) skrajny · krypto | 9 | 8 / 1 | +8.198% | -0,39…+16,79% | 1.87 | 97% | 2 | +738 USD |
| H1 przecięcie średnich · ETF USA | 13 | 4 / 9 | -1.174% | -11,51…+9,16% | -0.22 | 41% | 4 | -153 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 8 | 2 / 6 | -6.841% | -20,82…+7,13% | -0.96 | 17% | 2 | -547 USD |
| H1 przecięcie średnich · krypto | 112 | 25 / 87 | -3.646% | -5,62…-1,67% | -3.61 | <1% | 22 | -4084 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 9 | 0 / 9 | -10.500% | -19,88…-1,12% | -2.19 | 1% | 0 | -945 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 9 | 2 / 7 | -8.166% | -16,53…+0,20% | -1.91 | 3% | 2 | -735 USD |
| H2 RSI odbicie · krypto | 31 | 9 / 22 | -4.296% | -7,35…-1,24% | -2.76 | <1% | 9 | -1332 USD |
| H3 wybicie 20 świec · ETF Europa | 24 | 6 / 18 | -0.199% | -1,79…+1,39% | -0.25 | 40% | 2 | -48 EUR |
| H3 wybicie 20 świec · ETF USA | 16 | 11 / 5 | +3.740% | -2,08…+9,56% | 1.26 | 90% | 11 | +598 USD |
| H3 wybicie 20 świec · GPW | 56 | 30 / 26 | +6.030% | -3,72…+15,78% | 1.21 | 89% | 27 | +3377 PLN |
| H3 wybicie 20 świec · akcje USA | 31 | 10 / 21 | -3.154% | -7,48…+1,17% | -1.43 | 8% | 10 | -978 USD |
| H3 wybicie 20 świec · krypto | 153 | 50 / 103 | -1.538% | -2,85…-0,23% | -2.31 | 1% | 44 | -2354 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 51 | 15 / 36 | -2.839% | -6,77…+1,09% | -1.42 | 8% | 15 | -1448 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.968% | -9,30…+21,24% | 0.77 | 78% | 24 | +4416 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 67 | 16 / 51 | -4.318% | -8,09…-0,55% | -2.24 | 1% | 16 | -2893 USD |
| H4 kup i sprzedaj naraz · krypto | 329 | 97 / 232 | -2.796% | -3,84…-1,75% | -5.24 | <1% | 94 | -9199 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 9 | 0 / 9 | -9.139% | -17,65…-0,63% | -2.11 | 2% | 0 | -823 USD |
| H5 powrót do średniej · GPW | 22 | 3 / 19 | -13.270% | -22,25…-4,29% | -2.9 | <1% | 3 | -2919 PLN |
| H5 powrót do średniej · akcje USA | 14 | 1 / 13 | -8.573% | -15,14…-2,01% | -2.56 | <1% | 1 | -1200 USD |
| H5 powrót do średniej · krypto | 104 | 40 / 64 | -2.479% | -4,03…-0,93% | -3.13 | <1% | 40 | -2578 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 65 | 27 / 38 | +8.943% | -10,11…+27,99% | 0.92 | 82% | 24 | -682 USD, +6495 PLN |
| panika | 229 | 59 / 170 | -3.767% | -4,97…-2,56% | -6.11 | <1% | 51 | -4642 USD, -3079 EUR, -906 PLN |
| trend spadkowy | 836 | 271 / 565 | -2.533% | -3,35…-1,72% | -6.07 | <1% | 248 | -20278 USD, -896 PLN |
| trend wzrostowy | 67 | 16 / 51 | -5.781% | -9,54…-2,02% | -3.01 | <1% | 16 | -2201 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · trend spadkowy | 11 | 10 / 1 | +7.883% | +0,77…+15,00% | 2.17 | 98% | 4 | +867 USD |
| H1 przecięcie średnich · boczny | 2 | 0 / 2 | -10.237% | – | – | – | 0 | -205 USD |
| H1 przecięcie średnich · panika | 25 | 8 / 17 | -2.450% | -6,52…+1,62% | -1.18 | 12% | 8 | -612 USD |
| H1 przecięcie średnich · trend spadkowy | 105 | 24 / 81 | -3.435% | -5,79…-1,08% | -2.86 | <1% | 21 | -3690 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 6 | 2 / 4 | -4.607% | -22,18…+12,96% | -0.51 | 31% | 2 | -276 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 17 | 0 / 17 | -10.769% | -16,04…-5,50% | -4.01 | <1% | 0 | -430 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 51 | 11 / 40 | -7.269% | -10,54…-3,99% | -4.35 | <1% | 11 | -2278 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 5 | 1 / 4 | -6.087% | -14,94…+2,77% | -1.35 | 9% | 1 | -304 USD |
| H3 wybicie 20 świec · boczny | 20 | 11 / 9 | +12.236% | -13,88…+38,35% | 0.92 | 82% | 11 | +5 USD, +2442 PLN |
| H3 wybicie 20 świec · panika | 63 | 18 / 45 | -1.101% | -2,87…+0,67% | -1.22 | 11% | 11 | -120 USD, -48 EUR, -526 PLN |
| H3 wybicie 20 świec · trend spadkowy | 184 | 76 / 108 | -0.267% | -1,78…+1,25% | -0.35 | 36% | 70 | -2089 USD, +1599 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 13 | 2 / 11 | -5.128% | -12,75…+2,50% | -1.32 | 9% | 2 | -529 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 33 | 12 / 21 | +15.379% | -17,75…+48,51% | 0.91 | 82% | 9 | -482 USD, +5557 PLN |
| H4 kup i sprzedaj naraz · panika | 96 | 28 / 68 | -3.774% | -5,61…-1,94% | -4.02 | <1% | 27 | -2555 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 370 | 114 / 256 | -2.468% | -3,77…-1,16% | -3.7 | <1% | 106 | -9696 USD, +564 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 37 | 10 / 27 | -6.329% | -11,88…-0,78% | -2.23 | 1% | 10 | -807 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 28 | 5 / 23 | -6.667% | -10,23…-3,10% | -3.67 | <1% | 5 | -924 USD, -732 EUR, -210 PLN |
| H5 powrót do średniej · trend spadkowy | 115 | 36 / 79 | -4.439% | -6,37…-2,51% | -4.52 | <1% | 36 | -3393 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 6 | 1 / 5 | -4.729% | -11,98…+2,52% | -1.28 | 10% | 1 | -284 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 105 | 0 / 105 | -5.450% | -6,72…-4,18% | -8.42 | <1% | 0 | -4441 USD, -643 EUR, -638 PLN |
| koszty | 126 | 0 / 126 | -2.109% | -2,58…-1,63% | -8.7 | <1% | 0 | -2167 USD, -348 EUR, -143 PLN |
| stop | 571 | 0 / 571 | -9.717% | -10,73…-8,70% | -18.81 | <1% | 0 | -39453 USD, -2369 EUR, -13659 PLN |
| sygnał | 22 | 0 / 22 | -6.462% | -9,33…-3,60% | -4.42 | <1% | 0 | -1228 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 131 | 33 / 98 | -4.751% | -7,26…-2,24% | -3.71 | <1% | 33 | -6224 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 49 | -0.131 pkt % | -0.44 | nie |
| H1 przecięcie średnich | kupno | 21 | -0.395 pkt % | -0.93 | nie |
| H1 przecięcie średnich | opcja | 49 | -1.980 pkt % | -0.59 | nie |
| H2 RSI odbicie | CFD | 24 | +0.013 pkt % | 0.06 | nie |
| H2 RSI odbicie | kupno | 12 | -0.273 pkt % | -0.75 | nie |
| H2 RSI odbicie | opcja | 24 | +1.553 pkt % | 0.39 | nie |
| H3 wybicie 20 świec | CFD | 96 | +0.151 pkt % | 1.13 | nie |
| H3 wybicie 20 świec | kupno | 50 | +0.186 pkt % | 0.99 | nie |
| H3 wybicie 20 świec | opcja | 96 | +6.119 pkt % | 1.8 | nie |
| H4 kup i sprzedaj naraz | CFD | 170 | +0.064 pkt % | 0.53 | nie |
| H4 kup i sprzedaj naraz | kupno | 89 | -0.015 pkt % | -0.1 | nie |
| H4 kup i sprzedaj naraz | opcja | 170 | +2.419 pkt % | 0.93 | nie |
| H5 powrót do średniej | CFD | 52 | +0.148 pkt % | 0.8 | nie |
| H5 powrót do średniej | kupno | 25 | -0.184 pkt % | -0.73 | nie |
| H5 powrót do średniej | opcja | 52 | +1.843 pkt % | 0.94 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **pomógł** (ale nie bije losowania)
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **bez znaczenia**
- H1 przecięcie średnich | CFD: **zaszkodził**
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
| BTC-USD | kupno | wzrost | 49864.1797 | 51352.8398 | +2.79% (+28 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 51352.8398 | +2.56% (+26 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 51352.8398 | -3.42% (-34 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1652.35 | +3.86% (+39 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1652.35 | +3.63% (+36 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1652.35 | -4.49% (-45 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 61.26 | -0.27% (-3 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 61.26 | -0.50% (-5 USD) |
| SOL-USD | CFD | spadek | 61.3 | 61.26 | -0.36% (-4 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7676 | -6.40% (-64 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7676 | -6.63% (-66 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7676 | +5.77% (+58 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 477.92 | +2.10% (+21 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 477.92 | +1.87% (+19 USD) |
| BNB-USD | CFD | spadek | 467.17 | 477.92 | -2.73% (-27 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0482 | -4.28% (-43 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0482 | -4.51% (-45 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0482 | +3.65% (+36 USD) |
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
- Suma długich w USD: -271
- Suma długich w EUR: +17
- Suma długich w PLN: +71

To nie jest porada inwestycyjna.