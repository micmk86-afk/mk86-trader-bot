# Laboratorium na papierze: stan na 2026-12-30 08:39 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 872, na zysk: 271, na stratę: 601; pozycji, które były na minusie i zamknęły się na plusie: 256.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny | 8 | 4 / 4 | +0.948% | -2,62…+4,51% | 0.52 | 70% | 4 | +148 USD, -72 PLN |
| H1 przecięcie średnich | 88 | 22 / 66 | -3.292% | -5,67…-0,91% | -2.71 | <1% | 22 | -2980 USD, +83 PLN |
| H2 RSI odbicie | 51 | 10 / 41 | -8.802% | -13,22…-4,38% | -3.91 | <1% | 10 | -1463 USD, -732 EUR, -2293 PLN |
| H3 wybicie 20 świec | 187 | 73 / 114 | +1.335% | -1,55…+4,22% | 0.91 | 82% | 70 | -2749 USD, -235 EUR, +5480 PLN |
| H4 kup i sprzedaj naraz | 428 | 133 / 295 | -2.585% | -4,67…-0,50% | -2.43 | <1% | 121 | -10722 USD, -897 EUR, +554 PLN |
| H5 powrót do średniej | 110 | 29 / 81 | -5.600% | -7,98…-3,22% | -4.6 | <1% | 29 | -2580 USD, -732 EUR, -2848 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 349 | 129 / 220 | -0.256% | -0,38…-0,14% | -4.24 | <1% | 123 | -716 USD, -42 EUR, -137 PLN |
| kupno | 174 | 34 / 140 | -1.203% | -1,38…-1,02% | -13.13 | <1% | 30 | -2137 USD, -96 EUR, +140 PLN |
| opcja | 349 | 108 / 241 | -5.459% | -8,66…-2,26% | -3.34 | <1% | 103 | -17492 USD, -2460 EUR, +901 PLN |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 9 | 2 / 7 | -0.066% | -0,17…+0,04% | -1.26 | 10% | 0 | -6 EUR |
| ETF USA | 7 | 1 / 6 | -0.375% | -0,66…-0,09% | -2.58 | <1% | 0 | -26 USD |
| akcje USA | 13 | 4 / 9 | -0.109% | -0,52…+0,30% | -0.52 | 30% | 1 | -14 USD |
| krypto | 122 | 38 / 84 | -0.555% | -0,74…-0,37% | -5.85 | <1% | 14 | -677 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| ETF Europa | 45 | 5 / 40 | -5.772% | -8,63…-2,92% | -3.96 | <1% | 5 | -2597 EUR |
| ETF USA | 41 | 11 / 30 | -4.001% | -8,00…-0,00% | -1.96 | 2% | 11 | -1641 USD |
| GPW | 133 | 59 / 74 | +0.679% | -6,83…+8,19% | 0.18 | 57% | 47 | +904 PLN |
| akcje USA | 67 | 14 / 53 | -5.835% | -9,23…-2,44% | -3.37 | <1% | 14 | -3909 USD |
| krypto | 586 | 182 / 404 | -2.525% | -3,23…-1,81% | -6.97 | <1% | 179 | -14796 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 175 | 68 / 107 | -0.131% | -0,30…+0,04% | -1.49 | 7% | 66 | +133 USD, -43 EUR, -319 PLN |
| CFD · wzrost | 174 | 61 / 113 | -0.382% | -0,54…-0,22% | -4.64 | <1% | 57 | -849 USD, +2 EUR, +183 PLN |
| kupno · wzrost | 174 | 34 / 140 | -1.203% | -1,38…-1,02% | -13.13 | <1% | 30 | -2137 USD, -96 EUR, +140 PLN |
| opcja · spadek | 175 | 56 / 119 | -8.824% | -11,85…-5,80% | -5.72 | <1% | 55 | -3075 USD, -2154 EUR, -10212 PLN |
| opcja · wzrost | 174 | 52 / 122 | -2.074% | -7,70…+3,55% | -0.72 | 24% | 48 | -14417 USD, -305 EUR, +11113 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · GPW | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · krypto | 6 | 4 / 2 | +2.464% | -1,25…+6,18% | 1.3 | 90% | 4 | +148 USD |
| H1 przecięcie średnich · ETF USA | 5 | 0 / 5 | -9.155% | -19,80…+1,49% | -1.69 | 5% | 0 | -458 USD |
| H1 przecięcie średnich · GPW | 5 | 3 / 2 | +1.659% | -11,63…+14,94% | 0.24 | 59% | 3 | +83 PLN |
| H1 przecięcie średnich · akcje USA | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H1 przecięcie średnich · krypto | 76 | 19 / 57 | -2.852% | -5,25…-0,45% | -2.33 | <1% | 19 | -2167 USD |
| H2 RSI odbicie · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H2 RSI odbicie · GPW | 12 | 0 / 12 | -19.112% | -33,47…-4,75% | -2.61 | <1% | 0 | -2293 PLN |
| H2 RSI odbicie · akcje USA | 6 | 1 / 5 | -8.641% | -19,83…+2,55% | -1.51 | 7% | 1 | -518 USD |
| H2 RSI odbicie · krypto | 27 | 9 / 18 | -3.499% | -6,70…-0,30% | -2.14 | 2% | 9 | -945 USD |
| H3 wybicie 20 świec · ETF Europa | 18 | 2 / 16 | -1.305% | -2,65…+0,04% | -1.9 | 3% | 2 | -235 EUR |
| H3 wybicie 20 świec · ETF USA | 6 | 2 / 4 | +0.503% | -6,91…+7,91% | 0.13 | 55% | 2 | +30 USD |
| H3 wybicie 20 świec · GPW | 38 | 30 / 8 | +14.422% | +1,56…+27,28% | 2.2 | 99% | 27 | +5480 PLN |
| H3 wybicie 20 świec · akcje USA | 14 | 2 / 12 | -3.775% | -8,06…+0,51% | -1.72 | 4% | 2 | -528 USD |
| H3 wybicie 20 świec · krypto | 111 | 37 / 74 | -2.028% | -3,28…-0,78% | -3.18 | <1% | 37 | -2251 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 15 | 3 / 12 | -5.982% | -11,01…-0,96% | -2.33 | <1% | 3 | -897 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 30 | 9 / 21 | -4.043% | -9,00…+0,91% | -1.6 | 5% | 9 | -1213 USD |
| H4 kup i sprzedaj naraz · GPW | 60 | 26 / 34 | +0.923% | -12,42…+14,27% | 0.14 | 56% | 17 | +554 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 40 | 10 / 30 | -5.291% | -10,13…-0,45% | -2.14 | 2% | 10 | -2116 USD |
| H4 kup i sprzedaj naraz · krypto | 283 | 85 / 198 | -2.612% | -3,70…-1,52% | -4.7 | <1% | 82 | -7393 USD |
| H5 powrót do średniej · ETF Europa | 6 | 0 / 6 | -12.208% | -23,02…-1,40% | -2.21 | 1% | 0 | -732 EUR |
| H5 powrót do średniej · GPW | 16 | 0 / 16 | -17.800% | -29,00…-6,60% | -3.11 | <1% | 0 | -2848 PLN |
| H5 powrót do średniej · akcje USA | 5 | 1 / 4 | -7.832% | -21,66…+5,99% | -1.11 | 13% | 1 | -392 USD |
| H5 powrót do średniej · krypto | 83 | 28 / 55 | -2.636% | -4,25…-1,03% | -3.21 | <1% | 28 | -2188 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| boczny | 33 | 13 / 20 | +8.821% | -19,37…+37,01% | 0.61 | 73% | 10 | -276 USD, +3187 PLN |
| panika | 163 | 41 / 122 | -3.952% | -5,33…-2,58% | -5.63 | <1% | 40 | -3508 USD, -2597 EUR, -336 PLN |
| trend spadkowy | 635 | 209 / 426 | -2.366% | -3,26…-1,47% | -5.17 | <1% | 198 | -14749 USD, -275 PLN |
| trend wzrostowy | 41 | 8 / 33 | -8.501% | -12,80…-4,20% | -3.87 | <1% | 8 | -1813 USD, -1672 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| D3 RSI(2) skrajny · boczny | 2 | 0 / 2 | -3.599% | – | – | – | 0 | -72 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 6 | 4 / 2 | +2.464% | -1,25…+6,18% | 1.3 | 90% | 4 | +148 USD |
| H1 przecięcie średnich · panika | 17 | 5 / 12 | -3.170% | -7,85…+1,51% | -1.33 | 9% | 5 | -539 USD |
| H1 przecięcie średnich · trend spadkowy | 69 | 17 / 52 | -2.904% | -5,58…-0,22% | -2.12 | 2% | 17 | -2086 USD, +83 PLN |
| H1 przecięcie średnich · trend wzrostowy | 2 | 0 / 2 | -17.717% | – | – | – | 0 | -354 USD |
| H2 RSI odbicie · boczny | 2 | 0 / 2 | -44.534% | – | – | – | 0 | -891 PLN |
| H2 RSI odbicie · panika | 9 | 0 / 9 | -10.703% | -18,52…-2,89% | -2.69 | <1% | 0 | -231 USD, -732 EUR |
| H2 RSI odbicie · trend spadkowy | 38 | 9 / 29 | -6.847% | -10,61…-3,09% | -3.57 | <1% | 9 | -1199 USD, -1403 PLN |
| H2 RSI odbicie · trend wzrostowy | 2 | 1 / 1 | -1.656% | – | – | – | 1 | -33 USD |
| H3 wybicie 20 świec · boczny | 9 | 9 / 0 | +43.494% | -5,53…+92,52% | 1.74 | 96% | 9 | +3914 PLN |
| H3 wybicie 20 świec · panika | 38 | 7 / 31 | -1.808% | -3,35…-0,26% | -2.3 | 1% | 7 | -286 USD, -235 EUR, -166 PLN |
| H3 wybicie 20 świec · trend spadkowy | 133 | 57 / 76 | -0.162% | -1,76…+1,43% | -0.2 | 42% | 54 | -2085 USD, +1870 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 7 | 0 / 7 | -7.359% | -13,68…-1,04% | -2.28 | 1% | 0 | -377 USD, -138 PLN |
| H4 kup i sprzedaj naraz · boczny | 16 | 4 / 12 | +7.007% | -40,65…+54,67% | 0.29 | 61% | 1 | -276 USD, +1397 PLN |
| H4 kup i sprzedaj naraz · panika | 83 | 25 / 58 | -3.893% | -5,89…-1,90% | -3.83 | <1% | 24 | -2164 USD, -897 EUR, -170 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 302 | 98 / 204 | -2.118% | -3,54…-0,69% | -2.91 | <1% | 90 | -7257 USD, +861 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 27 | 6 / 21 | -9.483% | -15,43…-3,54% | -3.12 | <1% | 6 | -1026 USD, -1534 PLN |
| H5 powrót do średniej · boczny | 4 | 0 / 4 | -29.052% | -69,35…+11,25% | -1.41 | 8% | 0 | -1162 PLN |
| H5 powrót do średniej · panika | 16 | 4 / 12 | -6.379% | -11,60…-1,16% | -2.4 | <1% | 4 | -288 USD, -732 EUR |
| H5 powrót do średniej · trend spadkowy | 87 | 24 / 63 | -4.546% | -6,64…-2,45% | -4.25 | <1% | 24 | -2269 USD, -1686 PLN |
| H5 powrót do średniej · trend wzrostowy | 3 | 1 / 2 | -0.736% | -2,40…+0,93% | -0.87 | 19% | 1 | -22 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 88 | 0 / 88 | -5.662% | -7,08…-4,24% | -7.82 | <1% | 0 | -3911 USD, -643 EUR, -428 PLN |
| koszty | 112 | 0 / 112 | -2.236% | -2,79…-1,68% | -7.9 | <1% | 0 | -2098 USD, -334 EUR, -72 PLN |
| stop | 384 | 0 / 384 | -9.794% | -11,07…-8,52% | -15.05 | <1% | 0 | -24886 USD, -1700 EUR, -11024 PLN |
| sygnał | 17 | 0 / 17 | -6.370% | -9,63…-3,11% | -3.83 | <1% | 0 | -890 USD, -193 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| poza wynikami | 67 | 14 / 53 | -5.835% | -9,23…-2,44% | -3.37 | <1% | 14 | -3909 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D3 RSI(2) skrajny | CFD | 1 | +0.000 pkt % | 0 | nie |
| D3 RSI(2) skrajny | opcja | 1 | +0.000 pkt % | 0 | nie |
| H1 przecięcie średnich | CFD | 30 | +0.295 pkt % | 0.85 | nie |
| H1 przecięcie średnich | kupno | 12 | +0.120 pkt % | 0.37 | nie |
| H1 przecięcie średnich | opcja | 30 | +3.199 pkt % | 0.83 | nie |
| H2 RSI odbicie | CFD | 15 | -0.218 pkt % | -0.75 | nie |
| H2 RSI odbicie | kupno | 9 | -0.354 pkt % | -0.73 | nie |
| H2 RSI odbicie | opcja | 15 | -2.257 pkt % | -0.68 | nie |
| H3 wybicie 20 świec | CFD | 64 | +0.163 pkt % | 1.24 | nie |
| H3 wybicie 20 świec | kupno | 27 | -0.019 pkt % | -0.12 | nie |
| H3 wybicie 20 świec | opcja | 64 | +3.101 pkt % | 0.91 | nie |
| H4 kup i sprzedaj naraz | CFD | 137 | +0.188 pkt % | 1.61 | nie |
| H4 kup i sprzedaj naraz | kupno | 68 | +0.052 pkt % | 0.33 | nie |
| H4 kup i sprzedaj naraz | opcja | 137 | +2.500 pkt % | 1.85 | nie |
| H5 powrót do średniej | CFD | 37 | +0.057 pkt % | 0.24 | nie |
| H5 powrót do średniej | kupno | 18 | -0.179 pkt % | -0.54 | nie |
| H5 powrót do średniej | opcja | 37 | +0.974 pkt % | 0.39 | nie |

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
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 48567.9492 | -2.80% (-28 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48567.9492 | -3.01% (-30 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48567.9492 | +2.19% (+22 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1573.11 | -1.13% (-11 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1573.11 | -1.33% (-13 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1573.11 | +0.52% (+5 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.99 | -2.34% (-23 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.99 | -2.54% (-25 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.99 | +1.73% (+17 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.7558 | -7.84% (-78 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.7558 | -8.05% (-80 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.7558 | +7.23% (+72 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 459.36 | -1.87% (-19 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 459.36 | -2.08% (-21 USD) |
| BNB-USD | CFD | spadek | 467.17 | 459.36 | +1.26% (+13 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0466 | -7.54% (-75 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0466 | -7.75% (-78 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0466 | +6.94% (+69 USD) |
| AAPL | kupno | wzrost | 346.89 | 343.4 | -1.11% (-11 USD) |
| AAPL | CFD | wzrost | 346.89 | 343.4 | -1.14% (-11 USD) |
| AAPL | CFD | spadek | 346.89 | 343.4 | +0.87% (+9 USD) |
| MSFT | kupno | wzrost | 465.9225 | 461.84 | -0.98% (-10 USD) |
| MSFT | CFD | wzrost | 465.9225 | 461.84 | -1.01% (-10 USD) |
| MSFT | CFD | spadek | 465.9225 | 461.84 | +0.74% (+7 USD) |
| NVDA | kupno | wzrost | 138.655 | 140.11 | +0.95% (+9 USD) |
| NVDA | CFD | wzrost | 138.655 | 140.11 | +0.92% (+9 USD) |
| NVDA | CFD | spadek | 138.655 | 140.11 | -1.18% (-12 USD) |
| AMZN | kupno | wzrost | 272.18 | 273.99 | +0.57% (+6 USD) |
| AMZN | CFD | wzrost | 272.18 | 273.99 | +0.53% (+5 USD) |
| AMZN | CFD | spadek | 272.18 | 273.99 | -0.80% (-8 USD) |
| TSLA | kupno | wzrost | 388.907 | 384.24 | -1.30% (-13 USD) |
| TSLA | CFD | wzrost | 388.907 | 384.24 | -1.33% (-13 USD) |
| TSLA | CFD | spadek | 388.907 | 384.24 | +1.07% (+11 USD) |
| META | kupno | wzrost | 726.67 | 722.07 | -0.73% (-7 USD) |
| META | CFD | wzrost | 726.67 | 722.07 | -0.76% (-8 USD) |
| META | CFD | spadek | 726.67 | 722.07 | +0.50% (+5 USD) |
| JPM | kupno | wzrost | 310.37 | 311.19 | +0.16% (+2 USD) |
| JPM | CFD | wzrost | 310.37 | 311.19 | +0.13% (+1 USD) |
| JPM | CFD | spadek | 310.37 | 311.19 | -0.40% (-4 USD) |
| XOM | kupno | wzrost | 161.56 | 162.84 | +0.69% (+7 USD) |
| XOM | CFD | wzrost | 161.56 | 162.84 | +0.66% (+7 USD) |
| XOM | CFD | spadek | 161.56 | 162.84 | -0.92% (-9 USD) |
| SPY | kupno | wzrost | 736.57 | 736.27 | -0.14% (-1 USD) |
| SPY | CFD | wzrost | 736.57 | 736.27 | -0.13% (-1 USD) |
| SPY | CFD | spadek | 736.57 | 736.27 | -0.05% (-1 USD) |
| QQQ | kupno | wzrost | 676.042 | 674.72 | -0.30% (-3 USD) |
| QQQ | CFD | wzrost | 676.042 | 674.72 | -0.29% (-3 USD) |
| QQQ | CFD | spadek | 676.042 | 674.72 | +0.10% (+1 USD) |
| IWM | kupno | wzrost | 267.23 | 266.58 | -0.34% (-3 USD) |
| IWM | CFD | wzrost | 267.23 | 266.58 | -0.34% (-3 USD) |
| IWM | CFD | spadek | 267.23 | 266.58 | +0.15% (+2 USD) |
| GLD | kupno | wzrost | 328.95 | 324.24 | -1.53% (-15 USD) |
| GLD | CFD | wzrost | 328.95 | 324.24 | -1.52% (-15 USD) |
| GLD | CFD | spadek | 328.95 | 324.24 | +1.34% (+13 USD) |
| TLT | kupno | wzrost | 79.748 | 79.45 | -0.47% (-5 USD) |
| TLT | CFD | wzrost | 79.748 | 79.45 | -0.47% (-5 USD) |
| TLT | CFD | spadek | 79.748 | 79.45 | +0.28% (+3 USD) |
| EEM | kupno | wzrost | 56.26 | 56.73 | +0.74% (+7 USD) |
| EEM | CFD | wzrost | 56.26 | 56.73 | +0.74% (+7 USD) |
| EEM | CFD | spadek | 56.26 | 56.73 | -0.93% (-9 USD) |
| VWCE.DE | kupno | wzrost | 171.06 | 172.28 | +0.51% (+5 EUR) |
| VWCE.DE | CFD | wzrost | 171.06 | 172.28 | +0.58% (+6 EUR) |
| VWCE.DE | CFD | spadek | 171.06 | 172.28 | -0.85% (-8 EUR) |
| EUNL.DE | kupno | wzrost | 132.045 | 132.715 | +0.31% (+3 EUR) |
| EUNL.DE | CFD | wzrost | 132.045 | 132.715 | +0.37% (+4 EUR) |
| EUNL.DE | CFD | spadek | 132.045 | 132.715 | -0.64% (-6 EUR) |
| SXR8.DE | kupno | wzrost | 748.56 | 751.82 | +0.24% (+2 EUR) |
| SXR8.DE | CFD | wzrost | 748.56 | 751.82 | +0.30% (+3 EUR) |
| SXR8.DE | CFD | spadek | 748.56 | 751.82 | -0.57% (-6 EUR) |
| PKO.WA | kupno | wzrost | 105.0 | 108.84 | +3.26% (+33 PLN) |
| PKO.WA | CFD | wzrost | 105.0 | 108.84 | +3.42% (+34 PLN) |
| PKO.WA | CFD | spadek | 105.0 | 108.84 | -3.89% (-39 PLN) |
| PKN.WA | kupno | wzrost | 125.26 | 132.82 | +5.64% (+56 PLN) |
| PKN.WA | CFD | wzrost | 125.26 | 132.82 | +5.80% (+58 PLN) |
| PKN.WA | CFD | spadek | 125.26 | 132.82 | -6.27% (-63 PLN) |
| PZU.WA | kupno | wzrost | 67.6 | 69.14 | +1.88% (+19 PLN) |
| PZU.WA | CFD | wzrost | 67.6 | 69.14 | +2.04% (+20 PLN) |
| PZU.WA | CFD | spadek | 67.6 | 69.14 | -2.51% (-25 PLN) |
| KGH.WA | kupno | wzrost | 236.0 | 241.65 | +1.99% (+20 PLN) |
| KGH.WA | CFD | wzrost | 236.0 | 241.65 | +2.16% (+22 PLN) |
| KGH.WA | CFD | spadek | 236.0 | 241.65 | -2.63% (-26 PLN) |
| CDR.WA | kupno | wzrost | 309.4 | 307.2 | -1.11% (-11 PLN) |
| CDR.WA | CFD | wzrost | 309.4 | 307.2 | -0.94% (-9 PLN) |
| CDR.WA | CFD | spadek | 309.4 | 307.2 | +0.48% (+5 PLN) |
| ALE.WA | kupno | wzrost | 75.4 | 74.48 | -1.62% (-16 PLN) |
| ALE.WA | CFD | wzrost | 75.4 | 74.48 | -1.45% (-15 PLN) |
| ALE.WA | CFD | spadek | 75.4 | 74.48 | +0.99% (+10 PLN) |
| LPP.WA | kupno | wzrost | 32440.0 | 32540.0 | -0.09% (-1 PLN) |
| LPP.WA | CFD | wzrost | 32440.0 | 32540.0 | +0.08% (+1 PLN) |
| LPP.WA | CFD | spadek | 32440.0 | 32540.0 | -0.54% (-5 PLN) |
| DNP.WA | kupno | wzrost | 37.34 | 38.17 | +1.82% (+18 PLN) |
| DNP.WA | CFD | wzrost | 37.34 | 38.17 | +1.99% (+20 PLN) |
| DNP.WA | CFD | spadek | 37.34 | 38.17 | -2.46% (-25 PLN) |
| ETFBW20TR.WA | kupno | wzrost | 85.63 | 88.01 | +2.38% (+24 PLN) |
| ETFBW20TR.WA | CFD | wzrost | 85.63 | 88.01 | +2.55% (+25 PLN) |
| ETFBW20TR.WA | CFD | spadek | 85.63 | 88.01 | -3.01% (-30 PLN) |
- Suma długich w USD: -354
- Suma długich w EUR: +3
- Suma długich w PLN: +100

To nie jest porada inwestycyjna.