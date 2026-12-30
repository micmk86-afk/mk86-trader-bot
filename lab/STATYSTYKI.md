# Laboratorium na papierze: stan na 2026-12-30 15:50 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 982, na zysk: 297, na stratę: 685; pozycji, które były na minusie i zamknęły się na plusie: 278.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 12 | 7 / 5 | +0.849% | -1,66…+3,35% | 0.66 | 75% | 7 | +195 USD, -93 PLN |
| H1 przecięcie średnich | 97 | 22 / 75 | -3.630% | -5,85…-1,41% | -3.21 | <1% | 22 | -3604 USD, +83 PLN |
| H2 RSI odbicie | 64 | 14 / 50 | -7.988% | -11,98…-4,00% | -3.92 | <1% | 14 | -1774 USD, -1401 EUR, -1937 PLN |
| H3 wybicie 20 świec | 232 | 79 / 153 | +0.282% | -2,12…+2,69% | 0.23 | 59% | 72 | -3223 USD, -26 EUR, +3905 PLN |
| H4 kup i sprzedaj naraz | 456 | 141 / 315 | -1.792% | -4,43…+0,85% | -1.33 | 9% | 129 | -11691 USD, -897 EUR, +4418 PLN |
| H5 powrót do średniej | 121 | 34 / 87 | -5.368% | -7,65…-3,08% | -4.61 | <1% | 34 | -3053 USD, -732 EUR, -2710 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 392 | 144 / 248 | -0.261% | -0,37…-0,15% | -4.7 | <1% | 136 | -819 USD, -46 EUR, -157 PLN |
| kupno | 198 | 36 / 162 | -1.181% | -1,34…-1,02% | -14.35 | <1% | 32 | -2290 USD, -120 EUR, +70 PLN |
| opcja | 392 | 117 / 275 | -4.893% | -8,45…-1,33% | -2.69 | <1% | 110 | -20042 USD, -2891 EUR, +3755 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 12 | 5 / 7 | +0.004% | -0,11…+0,12% | 0.06 | 52% | 0 | +0 EUR |
| ETF USA | 10 | 1 / 9 | -0.404% | -0,60…-0,20% | -3.98 | <1% | 0 | -40 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 131 | 41 / 90 | -0.531% | -0,70…-0,36% | -5.95 | <1% | 14 | -695 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 60 | 11 / 49 | -5.095% | -7,60…-2,59% | -3.99 | <1% | 7 | -3057 EUR |
| ETF USA | 54 | 11 / 43 | -5.753% | -9,39…-2,12% | -3.1 | <1% | 11 | -3107 USD |
| GPW | 172 | 73 / 99 | +2.132% | -5,36…+9,62% | 0.56 | 71% | 61 | +3667 PLN |
| akcje USA | 69 | 17 / 52 | -5.510% | -8,82…-2,20% | -3.26 | <1% | 17 | -3802 USD |
| krypto | 627 | 185 / 442 | -2.590% | -3,27…-1,91% | -7.5 | <1% | 182 | -16242 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 194 | 76 / 118 | -0.141% | -0,30…+0,02% | -1.72 | 4% | 74 | +71 USD, -57 EUR, -287 PLN |
| CFD · wzrost | 198 | 68 / 130 | -0.379% | -0,53…-0,23% | -5.1 | <1% | 62 | -890 USD, +11 EUR, +130 PLN |
| kupno · wzrost | 198 | 36 / 162 | -1.181% | -1,34…-1,02% | -14.35 | <1% | 32 | -2290 USD, -120 EUR, +70 PLN |
| opcja · spadek | 194 | 60 / 134 | -8.625% | -11,44…-5,81% | -6.0 | <1% | 59 | -4126 USD, -2809 EUR, -9797 PLN |
| opcja · wzrost | 198 | 57 / 141 | -1.236% | -7,69…+5,22% | -0.38 | 35% | 51 | -15916 USD, -82 EUR, +13551 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 4 | 1 / 3 | -2.316% | -5,51…+0,88% | -1.42 | 8% | 1 | -93 PLN |
| D3 RSI(2) skrajny · akcje USA | 2 | 2 / 0 | +2.491% | – | – | – | 2 | +50 USD |
| D3 RSI(2) skrajny · krypto | 6 | 4 / 2 | +2.412% | -1,43…+6,26% | 1.23 | 89% | 4 | +145 USD |
| H1 przecięcie średnich · ETF USA | 9 | 0 / 9 | -9.686% | -16,91…-2,46% | -2.63 | <1% | 0 | -872 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 81 | 19 / 62 | -2.936% | -5,20…-0,68% | -2.55 | <1% | 19 | -2378 USD |
| H2 RSI odbicie · ETF Europa | 12 | 0 / 12 | -11.677% | -18,50…-4,85% | -3.35 | <1% | 0 | -1401 EUR |
| H2 RSI odbicie · ETF USA | 3 | 0 / 3 | -12.138% | -34,17…+9,90% | -1.08 | 14% | 0 | -364 USD |
| H2 RSI odbicie · GPW | 16 | 3 / 13 | -12.105% | -25,07…+0,86% | -1.83 | 3% | 3 | -1937 PLN |
| H2 RSI odbicie · akcje USA | 6 | 2 / 4 | -7.729% | -18,88…+3,42% | -1.36 | 9% | 2 | -464 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.506% | -6,70…-0,31% | -2.15 | 2% | 9 | -947 USD |
| H3 wybicie 20 świec · ETF Europa | 27 | 8 / 19 | -0.097% | -1,53…+1,33% | -0.13 | 45% | 4 | -26 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 53 | 30 / 23 | +7.368% | -2,50…+17,24% | 1.46 | 93% | 27 | +3905 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.763% | -8,04…+0,51% | -1.72 | 4% | 2 | -527 USD |
| H3 wybicie 20 świec · krypto | 132 | 37 / 95 | -2.066% | -3,16…-0,97% | -3.71 | <1% | 37 | -2727 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 33 | 9 / 24 | -4.658% | -9,43…+0,11% | -1.91 | 3% | 9 | -1537 USD |
| H4 kup i sprzedaj naraz · GPW | 74 | 33 / 41 | +5.971% | -9,30…+21,24% | 0.77 | 78% | 24 | +4418 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.288% | -10,13…-0,45% | -2.14 | 2% | 10 | -2115 USD |
| H4 kup i sprzedaj naraz · krypto | 294 | 86 / 208 | -2.734% | -3,80…-1,67% | -5.02 | <1% | 83 | -8039 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · ETF USA | 3 | 0 / 3 | -12.138% | -34,17…+9,90% | -1.08 | 14% | 0 | -364 USD |
| H5 powrót do średniej · GPW | 20 | 3 / 17 | -13.548% | -23,34…-3,75% | -2.71 | <1% | 3 | -2710 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 87 | 30 / 57 | -2.640% | -4,26…-1,02% | -3.2 | <1% | 30 | -2297 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 63 | 23 / 40 | +9.330% | -10,19…+28,85% | 0.94 | 83% | 20 | -480 USD, +6358 PLN |
| panika | 186 | 47 / 139 | -3.998% | -5,30…-2,69% | -6.0 | <1% | 42 | -3736 USD, -3057 EUR, -644 PLN |
| trend spadkowy | 692 | 219 / 473 | -2.529% | -3,38…-1,68% | -5.85 | <1% | 208 | -17123 USD, -375 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.497% | -12,80…-4,20% | -3.87 | <1% | 8 | -1811 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 10 | 7 / 3 | +1.739% | -0,75…+4,23% | 1.37 | 91% | 7 | +195 USD, -21 PLN |
| H1 przecięcie średnich · boczny | 2 | 0 / 2 | -10.237% | – | – | – | 0 | -205 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.171% | -7,88…+1,54% | -1.32 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 76 | 17 / 59 | -3.188% | -5,67…-0,70% | -2.51 | <1% | 17 | -2506 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 4 | 2 / 2 | -12.686% | -64,81…+39,44% | -0.48 | 32% | 2 | -507 PLN |
| H2 RSI odbicie · panika | 15 | 0 / 15 | -10.883% | -16,67…-5,10% | -3.69 | <1% | 0 | -231 USD, -1401 EUR |
| H2 RSI odbicie · trend spadkowy | 43 | 11 / 32 | -6.836% | -10,42…-3,25% | -3.73 | <1% | 11 | -1510 USD, -1429 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 21 | 9 / 12 | +12.602% | -11,27…+36,47% | 1.03 | 85% | 9 | +2646 PLN |
| H3 wybicie 20 świec · panika | 53 | 13 / 40 | -1.632% | -3,26…-0,01% | -1.97 | 2% | 9 | -366 USD, -26 EUR, -473 PLN |
| H3 wybicie 20 świec · trend spadkowy | 151 | 57 / 94 | -0.406% | -1,84…+1,02% | -0.56 | 29% | 54 | -2482 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.336% | -13,63…-1,05% | -2.29 | 1% | 0 | -376 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 28 | 10 / 18 | +17.901% | -21,14…+56,95% | 0.9 | 82% | 7 | -276 USD, +5288 PLN |
| H4 kup i sprzedaj naraz · panika | 85 | 25 / 60 | -3.978% | -5,94…-2,01% | -3.97 | <1% | 24 | -2314 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 316 | 100 / 216 | -2.291% | -3,68…-0,91% | -3.24 | <1% | 92 | -8075 USD, +835 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 6 | 2 / 4 | -16.618% | -46,65…+13,41% | -1.08 | 14% | 2 | -997 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.369% | -11,59…-1,15% | -2.39 | <1% | 4 | -287 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 96 | 27 / 69 | -4.643% | -6,70…-2,58% | -4.42 | <1% | 27 | -2744 USD, -1712 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 102 | 0 / 102 | -5.342% | -6,60…-4,08% | -8.31 | <1% | 0 | -4378 USD, -643 EUR, -428 PLN |
| koszty | 126 | 0 / 126 | -2.111% | -2,59…-1,63% | -8.64 | <1% | 0 | -2118 USD, -357 EUR, -184 PLN |
| stop | 438 | 0 / 438 | -9.820% | -11,01…-8,64% | -16.25 | <1% | 0 | -27462 USD, -2369 EUR, -13182 PLN |
| sygnał | 19 | 0 / 19 | -5.880% | -8,86…-2,90% | -3.86 | <1% | 0 | -924 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 69 | 17 / 52 | -5.510% | -8,82…-2,20% | -3.26 | <1% | 17 | -3802 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 36 | +0.196 pkt % | 0.59 | nie |
| H1 przecięcie średnich | kupno | 15 | -0.252 pkt % | -0.65 | nie |
| H1 przecięcie średnich | opcja | 36 | +2.057 pkt % | 0.56 | nie |
| H2 RSI odbicie | CFD | 20 | +0.086 pkt % | 0.32 | nie |
| H2 RSI odbicie | kupno | 10 | -0.322 pkt % | -0.74 | nie |
| H2 RSI odbicie | opcja | 20 | +3.748 pkt % | 0.82 | nie |
| H3 wybicie 20 świec | CFD | 78 | +0.062 pkt % | 0.47 | nie |
| H3 wybicie 20 świec | kupno | 40 | -0.188 pkt % | -1.1 | nie |
| H3 wybicie 20 świec | opcja | 78 | +3.288 pkt % | 0.81 | nie |
| H4 kup i sprzedaj naraz | CFD | 142 | +0.249 pkt % | 1.98 | nie |
| H4 kup i sprzedaj naraz | kupno | 72 | +0.079 pkt % | 0.47 | nie |
| H4 kup i sprzedaj naraz | opcja | 142 | +5.239 pkt % | 1.73 | nie |
| H5 powrót do średniej | CFD | 41 | +0.004 pkt % | 0.02 | nie |
| H5 powrót do średniej | kupno | 21 | -0.276 pkt % | -0.87 | nie |
| H5 powrót do średniej | opcja | 41 | -0.192 pkt % | -0.08 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49860.25 | 49065.25 | -1.79% (-18 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49065.25 | -2.01% (-20 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49065.25 | +1.18% (+12 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1584.5 | -0.40% (-4 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1584.5 | -0.61% (-6 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1584.5 | -0.22% (-2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.44 | -1.60% (-16 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.44 | -1.82% (-18 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.44 | +0.99% (+10 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.7546 | -7.97% (-80 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.7546 | -8.19% (-82 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.7546 | +7.36% (+74 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 460.55 | -1.67% (-17 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 460.55 | -1.89% (-19 USD) |
| BNB-USD | CFD | spadek | 467.44 | 460.55 | +1.06% (+11 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0468 | -6.97% (-70 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0468 | -7.18% (-72 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0468 | +6.35% (+64 USD) |
| AAPL | kupno | wzrost | 346.89 | 341.67 | -1.60% (-16 USD) |
| AAPL | CFD | wzrost | 346.89 | 341.67 | -1.65% (-17 USD) |
| AAPL | CFD | spadek | 346.89 | 341.67 | +1.35% (+14 USD) |
| MSFT | kupno | wzrost | 465.9225 | 465.64 | -0.16% (-2 USD) |
| MSFT | CFD | wzrost | 465.9225 | 465.64 | -0.21% (-2 USD) |
| MSFT | CFD | spadek | 465.9225 | 465.64 | -0.09% (-1 USD) |
| NVDA | kupno | wzrost | 137.878 | 137.975 | -0.03% (-0 USD) |
| NVDA | CFD | wzrost | 137.878 | 137.975 | -0.08% (-1 USD) |
| NVDA | CFD | spadek | 137.878 | 137.975 | -0.22% (-2 USD) |
| AMZN | kupno | wzrost | 272.18 | 274.66 | +0.81% (+8 USD) |
| AMZN | CFD | wzrost | 272.18 | 274.66 | +0.76% (+8 USD) |
| AMZN | CFD | spadek | 272.18 | 274.66 | -1.06% (-11 USD) |
| TSLA | kupno | wzrost | 388.907 | 386.6008 | -0.69% (-7 USD) |
| TSLA | CFD | wzrost | 388.907 | 386.6008 | -0.74% (-7 USD) |
| TSLA | CFD | spadek | 388.907 | 386.6008 | +0.44% (+4 USD) |
| META | kupno | wzrost | 726.67 | 712.6 | -2.04% (-20 USD) |
| META | CFD | wzrost | 726.67 | 712.6 | -2.09% (-21 USD) |
| META | CFD | spadek | 726.67 | 712.6 | +1.79% (+18 USD) |
| JPM | kupno | wzrost | 310.37 | 310.3079 | -0.12% (-1 USD) |
| JPM | CFD | wzrost | 310.37 | 310.3079 | -0.17% (-2 USD) |
| JPM | CFD | spadek | 310.37 | 310.3079 | -0.13% (-1 USD) |
| XOM | kupno | wzrost | 161.3 | 162.18 | +0.45% (+4 USD) |
| XOM | CFD | wzrost | 161.3 | 162.18 | +0.40% (+4 USD) |
| XOM | CFD | spadek | 161.3 | 162.18 | -0.70% (-7 USD) |
| SPY | kupno | wzrost | 736.55 | 735.23 | -0.28% (-3 USD) |
| SPY | CFD | wzrost | 736.55 | 735.23 | -0.29% (-3 USD) |
| SPY | CFD | spadek | 736.55 | 735.23 | +0.07% (+1 USD) |
| QQQ | kupno | wzrost | 676.042 | 675.35 | -0.20% (-2 USD) |
| QQQ | CFD | wzrost | 676.042 | 675.35 | -0.21% (-2 USD) |
| QQQ | CFD | spadek | 676.042 | 675.35 | -0.01% (-0 USD) |
| IWM | kupno | wzrost | 267.23 | 264.44 | -1.14% (-11 USD) |
| IWM | CFD | wzrost | 267.23 | 264.44 | -1.15% (-12 USD) |
| IWM | CFD | spadek | 267.23 | 264.44 | +0.93% (+9 USD) |
| GLD | kupno | wzrost | 328.95 | 324.595 | -1.42% (-14 USD) |
| GLD | CFD | wzrost | 328.95 | 324.595 | -1.43% (-14 USD) |
| GLD | CFD | spadek | 328.95 | 324.595 | +1.21% (+12 USD) |
| TLT | kupno | wzrost | 79.748 | 79.2925 | -0.67% (-7 USD) |
| TLT | CFD | wzrost | 79.748 | 79.2925 | -0.68% (-7 USD) |
| TLT | CFD | spadek | 79.748 | 79.2925 | +0.46% (+5 USD) |
| EEM | kupno | wzrost | 56.26 | 56.725 | +0.73% (+7 USD) |
| EEM | CFD | wzrost | 56.26 | 56.725 | +0.72% (+7 USD) |
| EEM | CFD | spadek | 56.26 | 56.725 | -0.94% (-9 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 173.14 | +1.02% (+10 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 173.14 | +1.06% (+11 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 173.14 | -1.37% (-14 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 133.385 | +0.81% (+8 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 133.385 | +0.86% (+9 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 133.385 | -1.17% (-12 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 755.94 | +0.79% (+8 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 755.94 | +0.83% (+8 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 755.94 | -1.14% (-11 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.66 | +3.09% (+31 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.66 | +3.23% (+32 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.66 | -3.74% (-37 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.62 | +5.48% (+55 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.62 | +5.62% (+56 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.62 | -6.13% (-61 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.24 | +2.03% (+20 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.24 | +2.17% (+22 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.24 | -2.68% (-27 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.7 | +2.02% (+20 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.7 | +2.16% (+22 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.7 | -2.67% (-27 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 306.2 | -1.43% (-14 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 306.2 | -1.29% (-13 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 306.2 | +0.78% (+8 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 75.17 | -0.71% (-7 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 75.17 | -0.56% (-6 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 75.17 | +0.05% (+0 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32780.0 | +0.65% (+6 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32780.0 | +0.79% (+8 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32780.0 | -1.30% (-13 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 37.7 | +0.56% (+6 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 37.7 | +0.71% (+7 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 37.7 | -1.22% (-12 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 87.78 | +2.11% (+21 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 87.78 | +2.25% (+23 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 87.78 | -2.77% (-28 PLN) |
- Suma długich w USD: -355
- Suma długich w EUR: +17
- Suma długich w PLN: +92

To nie jest porada inwestycyjna.