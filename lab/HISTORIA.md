# Laboratorium: te same pomysły na danych z ok. 2 lat (2025-01-24 – 2026-12-25)

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.

**Transakcji zamkniętych: 193434, na zysk: 73535, na stratę: 119899; pozycji, które były na minusie i zamknęły się na plusie: 67611.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| D1 trzy dni w jedną stronę | 4786 | 2049 / 2737 | -1.592% | -2.72 | 1727 | -35535 USD, +7885 EUR, -48535 PLN |
| D2 trend SMA20/50 | 718 | 313 / 405 | +9.392% | 2.95 | 290 | +78019 USD, +11493 EUR, -22079 PLN |
| D3 RSI(2) skrajny | 5198 | 2991 / 2207 | -0.849% | -2.08 | 2418 | -10472 USD, -3129 EUR, -30530 PLN |
| H1 przecięcie średnich | 24302 | 7755 / 16547 | -2.154% | -11.4 | 7140 | -332400 USD, -38465 EUR, -152515 PLN |
| H2 RSI odbicie | 11863 | 4589 / 7274 | -0.878% | -3.07 | 4223 | -101901 USD, +11737 EUR, -13954 PLN |
| H3 wybicie 20 świec | 43564 | 16667 / 26897 | -1.570% | -14.78 | 15142 | -496607 USD, -53756 EUR, -133743 PLN |
| H4 kup i sprzedaj naraz | 80122 | 29686 / 50436 | -1.535% | -15.89 | 27971 | -1029547 USD, -48589 EUR, -151410 PLN |
| H5 powrót do średniej | 22881 | 9485 / 13396 | -1.036% | -5.69 | 8700 | -256190 USD, +11566 EUR, +7677 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| CFD | 77264 | 30023 / 47241 | -0.192% | -28.89 | 27695 | -111126 USD, -4468 EUR, -33106 PLN |
| kupno | 38906 | 15609 / 23297 | -0.142% | -14.98 | 14317 | -32533 USD, -3463 EUR, -19175 PLN |
| opcja | 77264 | 27903 / 49361 | -3.400% | -21.59 | 25599 | -2040972 USD, -93328 EUR, -492809 PLN |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| ETF Europa | 12301 | 4743 / 7558 | -0.823% | -2.76 | 4360 | -101259 EUR |
| ETF USA | 20370 | 8248 / 12122 | -1.268% | -5.12 | 7678 | -258205 USD |
| GPW | 35716 | 13625 / 22091 | -1.526% | -8.07 | 12256 | -545089 PLN |
| akcje USA | 26960 | 10835 / 16125 | -1.415% | -6.25 | 10305 | -381488 USD |
| krypto | 98087 | 36084 / 62003 | -1.575% | -29.67 | 33012 | -1544937 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| CFD · spadek | 38358 | 14565 / 23793 | -0.216% | -23.02 | 13521 | -54494 USD, -2741 EUR, -25732 PLN |
| CFD · wzrost | 38906 | 15458 / 23448 | -0.169% | -17.89 | 14174 | -56632 USD, -1727 EUR, -7374 PLN |
| kupno · wzrost | 38906 | 15609 / 23297 | -0.142% | -14.98 | 14317 | -32533 USD, -3463 EUR, -19175 PLN |
| opcja · spadek | 38358 | 13388 / 24970 | -4.485% | -20.41 | 12351 | -1076763 USD, -102784 EUR, -540810 PLN |
| opcja · wzrost | 38906 | 14515 / 24391 | -2.331% | -10.34 | 13248 | -964209 USD, +9456 EUR, +48002 PLN |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| D1 trzy dni w jedną stronę · ETF Europa | 409 | 199 / 210 | +1.928% | 0.92 | 129 | +7885 EUR |
| D1 trzy dni w jedną stronę · ETF USA | 795 | 365 / 430 | +0.846% | 0.52 | 266 | +6727 USD |
| D1 trzy dni w jedną stronę · GPW | 1095 | 432 / 663 | -4.432% | -3.85 | 359 | -48535 PLN |
| D1 trzy dni w jedną stronę · akcje USA | 1127 | 493 / 634 | +0.291% | 0.21 | 413 | +3275 USD |
| D1 trzy dni w jedną stronę · krypto | 1360 | 560 / 800 | -3.348% | -3.87 | 560 | -45536 USD |
| D2 trend SMA20/50 · ETF Europa | 38 | 20 / 18 | +30.245% | 1.84 | 20 | +11493 EUR |
| D2 trend SMA20/50 · ETF USA | 128 | 70 / 58 | +18.302% | 2.42 | 58 | +23426 USD |
| D2 trend SMA20/50 · GPW | 200 | 54 / 146 | -11.040% | -2.12 | 48 | -22079 PLN |
| D2 trend SMA20/50 · akcje USA | 194 | 69 / 125 | -2.298% | -0.41 | 64 | -4459 USD |
| D2 trend SMA20/50 · krypto | 158 | 100 / 58 | +37.375% | 5.03 | 100 | +59052 USD |
| D3 RSI(2) skrajny · ETF Europa | 457 | 252 / 205 | -0.685% | -0.54 | 199 | -3129 EUR |
| D3 RSI(2) skrajny · ETF USA | 890 | 544 / 346 | +0.263% | 0.26 | 349 | +2339 USD |
| D3 RSI(2) skrajny · GPW | 1241 | 660 / 581 | -2.460% | -2.84 | 497 | -30530 PLN |
| D3 RSI(2) skrajny · akcje USA | 1227 | 699 / 528 | -0.230% | -0.25 | 543 | -2826 USD |
| D3 RSI(2) skrajny · krypto | 1383 | 836 / 547 | -0.722% | -1.05 | 830 | -9984 USD |
| H1 przecięcie średnich · ETF Europa | 1533 | 497 / 1036 | -2.509% | -2.8 | 450 | -38465 EUR |
| H1 przecięcie średnich · ETF USA | 2265 | 757 / 1508 | -2.675% | -3.18 | 725 | -60578 USD |
| H1 przecięcie średnich · GPW | 4707 | 1388 / 3319 | -3.240% | -5.74 | 1259 | -152515 PLN |
| H1 przecięcie średnich · akcje USA | 2994 | 1029 / 1965 | -1.679% | -2.18 | 965 | -50284 USD |
| H1 przecięcie średnich · krypto | 12803 | 4084 / 8719 | -1.730% | -12.41 | 3741 | -221538 USD |
| H2 RSI odbicie · ETF Europa | 767 | 328 / 439 | +1.530% | 1.12 | 321 | +11737 EUR |
| H2 RSI odbicie · ETF USA | 1422 | 584 / 838 | +0.303% | 0.3 | 563 | +4309 USD |
| H2 RSI odbicie · GPW | 2212 | 851 / 1361 | -0.631% | -0.76 | 748 | -13954 PLN |
| H2 RSI odbicie · akcje USA | 1789 | 673 / 1116 | -1.147% | -1.15 | 652 | -20517 USD |
| H2 RSI odbicie · krypto | 5673 | 2153 / 3520 | -1.511% | -6.4 | 1939 | -85693 USD |
| H3 wybicie 20 świec · ETF Europa | 3097 | 1095 / 2002 | -1.736% | -3.93 | 970 | -53756 EUR |
| H3 wybicie 20 świec · ETF USA | 4592 | 1959 / 2633 | -1.849% | -4.8 | 1830 | -84885 USD |
| H3 wybicie 20 świec · GPW | 8570 | 3334 / 5236 | -1.561% | -4.82 | 2992 | -133743 PLN |
| H3 wybicie 20 świec · akcje USA | 5980 | 2473 / 3507 | -2.057% | -5.81 | 2351 | -123016 USD |
| H3 wybicie 20 świec · krypto | 21325 | 7806 / 13519 | -1.354% | -14.01 | 6999 | -288705 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 4520 | 1712 / 2808 | -1.075% | -2.14 | 1679 | -48589 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 8115 | 3079 / 5036 | -1.721% | -4.41 | 3036 | -139653 USD |
| H4 kup i sprzedaj naraz · GPW | 13311 | 4964 / 8347 | -1.137% | -3.55 | 4580 | -151410 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 10705 | 4152 / 6553 | -1.511% | -4.15 | 4112 | -161738 USD |
| H4 kup i sprzedaj naraz · krypto | 43471 | 15779 / 27692 | -1.675% | -21.7 | 14564 | -728156 USD |
| H5 powrót do średniej · ETF Europa | 1480 | 640 / 840 | +0.781% | 0.84 | 592 | +11566 EUR |
| H5 powrót do średniej · ETF USA | 2163 | 890 / 1273 | -0.457% | -0.57 | 851 | -9889 USD |
| H5 powrót do średniej · GPW | 4380 | 1942 / 2438 | +0.175% | 0.33 | 1773 | +7677 PLN |
| H5 powrót do średniej · akcje USA | 2944 | 1247 / 1697 | -0.745% | -1.06 | 1205 | -21924 USD |
| H5 powrót do średniej · krypto | 11914 | 4766 / 7148 | -1.883% | -13.59 | 4279 | -224377 USD |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2)
- D1 trzy dni w jedną stronę | CFD: **zaszkodził**
- D1 trzy dni w jedną stronę | kupno: **bez znaczenia**
- D1 trzy dni w jedną stronę | opcja: **zaszkodził**
- D2 trend SMA20/50 | CFD: **bez znaczenia**
- D2 trend SMA20/50 | kupno: **pomógł**
- D2 trend SMA20/50 | opcja: **pomógł**
- D3 RSI(2) skrajny | CFD: **bez znaczenia**
- D3 RSI(2) skrajny | kupno: **bez znaczenia**
- D3 RSI(2) skrajny | opcja: **zaszkodził**
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **zaszkodził**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H2 RSI odbicie | CFD: **zaszkodził**
- H2 RSI odbicie | kupno: **zaszkodził**
- H2 RSI odbicie | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **zaszkodził**
- H3 wybicie 20 świec | kupno: **zaszkodził**
- H3 wybicie 20 świec | opcja: **zaszkodził**
- H4 kup i sprzedaj naraz | CFD: **zaszkodził**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**
- H5 powrót do średniej | CFD: **zaszkodził**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **zaszkodził**

To nie jest porada inwestycyjna.