# Laboratorium: te same pomysły na danych z ok. 2 lat (2025-01-24 – 2026-12-25)

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.

**Transakcji zamkniętych: 193360, na zysk: 73519, na stratę: 119841; pozycji, które były na minusie i zamknęły się na plusie: 67588.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| D1 trzy dni w jedną stronę | 4786 | 2049 / 2737 | -1.592% | -2.72 | 1727 | -35535 USD, +7885 EUR, -48535 PLN |
| D2 trend SMA20/50 | 718 | 313 / 405 | +9.392% | 2.95 | 290 | +78019 USD, +11493 EUR, -22079 PLN |
| D3 RSI(2) skrajny | 5198 | 2991 / 2207 | -0.849% | -2.08 | 2418 | -10472 USD, -3129 EUR, -30530 PLN |
| H1 przecięcie średnich | 24303 | 7759 / 16544 | -2.145% | -11.34 | 7136 | -331733 USD, -38465 EUR, -151137 PLN |
| H2 RSI odbicie | 11850 | 4587 / 7263 | -0.876% | -3.06 | 4218 | -102302 USD, +11737 EUR, -13264 PLN |
| H3 wybicie 20 świec | 43545 | 16659 / 26886 | -1.579% | -14.86 | 15132 | -498955 USD, -53756 EUR, -134665 PLN |
| H4 kup i sprzedaj naraz | 80087 | 29669 / 50418 | -1.526% | -15.79 | 27951 | -1025119 USD, -48589 EUR, -148499 PLN |
| H5 powrót do średniej | 22873 | 9492 / 13381 | -1.024% | -5.62 | 8716 | -255054 USD, +11566 EUR, +9343 PLN |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| CFD | 77238 | 30016 / 47222 | -0.192% | -28.82 | 27684 | -110872 USD, -4468 EUR, -33012 PLN |
| kupno | 38884 | 15601 / 23283 | -0.142% | -14.96 | 14310 | -32549 USD, -3463 EUR, -19071 PLN |
| opcja | 77238 | 27902 / 49336 | -3.390% | -21.51 | 25594 | -2037730 USD, -93328 EUR, -487283 PLN |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| ETF Europa | 12301 | 4743 / 7558 | -0.823% | -2.76 | 4360 | -101259 EUR |
| ETF USA | 20390 | 8250 / 12140 | -1.265% | -5.11 | 7683 | -257921 USD |
| GPW | 35725 | 13637 / 22088 | -1.510% | -7.97 | 12276 | -539366 PLN |
| akcje USA | 26969 | 10842 / 16127 | -1.410% | -6.22 | 10310 | -380158 USD |
| krypto | 97975 | 36047 / 61928 | -1.575% | -29.65 | 32959 | -1543072 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| CFD · spadek | 38354 | 14569 / 23785 | -0.216% | -22.95 | 13520 | -54254 USD, -2741 EUR, -25738 PLN |
| CFD · wzrost | 38884 | 15447 / 23437 | -0.169% | -17.86 | 14164 | -56618 USD, -1727 EUR, -7274 PLN |
| kupno · wzrost | 38884 | 15601 / 23283 | -0.142% | -14.96 | 14310 | -32549 USD, -3463 EUR, -19071 PLN |
| opcja · spadek | 38354 | 13396 / 24958 | -4.464% | -20.3 | 12354 | -1069128 USD, -102784 EUR, -540367 PLN |
| opcja · wzrost | 38884 | 14506 / 24378 | -2.330% | -10.33 | 13240 | -968603 USD, +9456 EUR, +53084 PLN |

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
| H1 przecięcie średnich · ETF USA | 2277 | 761 / 1516 | -2.657% | -3.16 | 729 | -60492 USD |
| H1 przecięcie średnich · GPW | 4706 | 1391 / 3315 | -3.212% | -5.68 | 1262 | -151137 PLN |
| H1 przecięcie średnich · akcje USA | 2994 | 1031 / 1963 | -1.643% | -2.13 | 967 | -49179 USD |
| H1 przecięcie średnich · krypto | 12793 | 4079 / 8714 | -1.736% | -12.45 | 3728 | -222062 USD |
| H2 RSI odbicie · ETF Europa | 767 | 328 / 439 | +1.530% | 1.12 | 321 | +11737 EUR |
| H2 RSI odbicie · ETF USA | 1422 | 581 / 841 | +0.239% | 0.23 | 560 | +3404 USD |
| H2 RSI odbicie · GPW | 2214 | 853 / 1361 | -0.599% | -0.72 | 750 | -13264 PLN |
| H2 RSI odbicie · akcje USA | 1789 | 670 / 1119 | -1.208% | -1.21 | 649 | -21615 USD |
| H2 RSI odbicie · krypto | 5658 | 2155 / 3503 | -1.486% | -6.31 | 1938 | -84091 USD |
| H3 wybicie 20 świec · ETF Europa | 3097 | 1095 / 2002 | -1.736% | -3.93 | 970 | -53756 EUR |
| H3 wybicie 20 świec · ETF USA | 4595 | 1959 / 2636 | -1.873% | -4.88 | 1830 | -86063 USD |
| H3 wybicie 20 świec · GPW | 8572 | 3332 / 5240 | -1.571% | -4.85 | 2990 | -134665 PLN |
| H3 wybicie 20 świec · akcje USA | 5984 | 2475 / 3509 | -2.065% | -5.84 | 2353 | -123598 USD |
| H3 wybicie 20 świec · krypto | 21297 | 7798 / 13499 | -1.358% | -14.04 | 6989 | -289294 USD |
| H4 kup i sprzedaj naraz · ETF Europa | 4520 | 1712 / 2808 | -1.075% | -2.14 | 1679 | -48589 EUR |
| H4 kup i sprzedaj naraz · ETF USA | 8126 | 3086 / 5040 | -1.671% | -4.27 | 3043 | -135800 USD |
| H4 kup i sprzedaj naraz · GPW | 13311 | 4967 / 8344 | -1.116% | -3.47 | 4589 | -148499 PLN |
| H4 kup i sprzedaj naraz · akcje USA | 10707 | 4157 / 6550 | -1.492% | -4.1 | 4115 | -159725 USD |
| H4 kup i sprzedaj naraz · krypto | 43423 | 15747 / 27676 | -1.680% | -21.76 | 14525 | -729595 USD |
| H5 powrót do średniej · ETF Europa | 1480 | 640 / 840 | +0.781% | 0.84 | 592 | +11566 EUR |
| H5 powrót do średniej · ETF USA | 2157 | 884 / 1273 | -0.531% | -0.66 | 848 | -11461 USD |
| H5 powrót do średniej · GPW | 4386 | 1948 / 2438 | +0.213% | 0.4 | 1781 | +9343 PLN |
| H5 powrót do średniej · akcje USA | 2947 | 1248 / 1699 | -0.748% | -1.07 | 1206 | -22031 USD |
| H5 powrót do średniej · krypto | 11903 | 4772 / 7131 | -1.861% | -13.44 | 4289 | -221562 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| boczny | 29593 | 11181 / 18412 | -1.181% | -6.96 | 10294 | -324299 USD, +28649 EUR, -53838 PLN |
| panika | 25843 | 10001 / 15842 | -1.847% | -12.03 | 9210 | -346193 USD, -16515 EUR, -114718 PLN |
| trend spadkowy | 60534 | 22932 / 37602 | -1.384% | -13.5 | 20955 | -706795 USD, +510 EUR, -131729 PLN |
| trend wzrostowy | 77390 | 29405 / 47985 | -1.495% | -13.87 | 27129 | -803863 USD, -113903 EUR, -239080 PLN |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| D1 trzy dni w jedną stronę · boczny | 692 | 262 / 430 | -4.944% | -3.81 | 235 | -26267 USD, -1042 EUR, -6902 PLN |
| D1 trzy dni w jedną stronę · panika | 681 | 337 / 344 | +0.611% | 0.45 | 267 | +9309 USD, -2028 EUR, -3117 PLN |
| D1 trzy dni w jedną stronę · trend spadkowy | 1280 | 534 / 746 | -2.307% | -1.95 | 478 | -12680 USD, -1235 EUR, -15611 PLN |
| D1 trzy dni w jedną stronę · trend wzrostowy | 2133 | 916 / 1217 | -0.779% | -0.84 | 747 | -5897 USD, +12190 EUR, -22906 PLN |
| D2 trend SMA20/50 · boczny | 545 | 249 / 296 | +14.037% | 3.68 | 235 | +81277 USD, +4580 EUR, -9353 PLN |
| D2 trend SMA20/50 · panika | 105 | 34 / 71 | -6.544% | -0.9 | 28 | -4579 USD, +5580 EUR, -7872 PLN |
| D2 trend SMA20/50 · trend spadkowy | 48 | 30 / 18 | +13.430% | 1.43 | 27 | +6365 USD, +1334 EUR, -1253 PLN |
| D2 trend SMA20/50 · trend wzrostowy | 20 | 0 / 20 | -43.223% | -4.54 | 0 | -5043 USD, -3601 PLN |
| D3 RSI(2) skrajny · boczny | 704 | 367 / 337 | -3.513% | -3.19 | 283 | -21270 USD, -3958 EUR, +494 PLN |
| D3 RSI(2) skrajny · panika | 662 | 411 / 251 | +1.432% | 1.28 | 344 | +18396 USD, +592 EUR, -9505 PLN |
| D3 RSI(2) skrajny · trend spadkowy | 1473 | 877 / 596 | -0.456% | -0.59 | 747 | +8428 USD, -2678 EUR, -12471 PLN |
| D3 RSI(2) skrajny · trend wzrostowy | 2359 | 1336 / 1023 | -0.939% | -1.54 | 1044 | -16025 USD, +2914 EUR, -9047 PLN |
| H1 przecięcie średnich · boczny | 3685 | 1094 / 2591 | -2.600% | -5.6 | 1000 | -80057 USD, +1099 EUR, -16840 PLN |
| H1 przecięcie średnich · panika | 3154 | 1063 / 2091 | -2.525% | -6.07 | 989 | -47649 USD, -3484 EUR, -28518 PLN |
| H1 przecięcie średnich · trend spadkowy | 7866 | 2545 / 5321 | -1.654% | -5.46 | 2327 | -109075 USD, -1243 EUR, -19767 PLN |
| H1 przecięcie średnich · trend wzrostowy | 9598 | 3057 / 6541 | -2.248% | -6.56 | 2820 | -94953 USD, -34838 EUR, -86011 PLN |
| H2 RSI odbicie · boczny | 1832 | 747 / 1085 | +0.544% | 0.71 | 702 | +552 USD, +1446 EUR, +7970 PLN |
| H2 RSI odbicie · panika | 1537 | 642 / 895 | +0.182% | 0.24 | 594 | +4814 USD, +320 EUR, -2342 PLN |
| H2 RSI odbicie · trend spadkowy | 3786 | 1416 / 2370 | -1.467% | -3.25 | 1265 | -52996 USD, -3239 EUR, +705 PLN |
| H2 RSI odbicie · trend wzrostowy | 4695 | 1782 / 2913 | -1.300% | -2.66 | 1657 | -54671 USD, +13210 EUR, -19596 PLN |
| H3 wybicie 20 świec · boczny | 6448 | 2397 / 4051 | -1.838% | -7.12 | 2161 | -100480 USD, +1939 EUR, -19993 PLN |
| H3 wybicie 20 świec · panika | 5882 | 2255 / 3627 | -2.234% | -9.34 | 2070 | -97853 USD, -3432 EUR, -30111 PLN |
| H3 wybicie 20 świec · trend spadkowy | 13156 | 5085 / 8071 | -1.285% | -7.18 | 4575 | -127471 USD, +3563 EUR, -45115 PLN |
| H3 wybicie 20 świec · trend wzrostowy | 18059 | 6922 / 11137 | -1.486% | -8.05 | 6326 | -173151 USD, -55827 EUR, -39446 PLN |
| H4 kup i sprzedaj naraz · boczny | 12282 | 4635 / 7647 | -1.260% | -5.15 | 4356 | -159938 USD, +18094 EUR, -12921 PLN |
| H4 kup i sprzedaj naraz · panika | 10922 | 4038 / 6884 | -2.059% | -8.7 | 3824 | -189845 USD, -3024 EUR, -32002 PLN |
| H4 kup i sprzedaj naraz · trend spadkowy | 25619 | 9417 / 16202 | -1.487% | -9.54 | 8814 | -331093 USD, -2005 EUR, -47896 PLN |
| H4 kup i sprzedaj naraz · trend wzrostowy | 31264 | 11579 / 19685 | -1.476% | -8.69 | 10957 | -344243 USD, -61654 EUR, -55680 PLN |
| H5 powrót do średniej · boczny | 3405 | 1430 / 1975 | -0.232% | -0.49 | 1322 | -18115 USD, +6491 EUR, +3708 PLN |
| H5 powrót do średniej · panika | 2900 | 1221 / 1679 | -1.761% | -3.62 | 1094 | -38786 USD, -11040 EUR, -1251 PLN |
| H5 powrót do średniej · trend spadkowy | 7306 | 3028 / 4278 | -0.993% | -3.38 | 2722 | -88273 USD, +6014 EUR, +9678 PLN |
| H5 powrót do średniej · trend wzrostowy | 9262 | 3813 / 5449 | -1.107% | -3.61 | 3578 | -109881 USD, +10101 EUR, -2792 PLN |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| czas | 21458 | 0 / 21458 | -9.582% | -101.41 | 0 | -1399880 USD, -182007 EUR, -474130 PLN |
| koszty | 9880 | 0 / 9880 | -3.711% | -55.66 | 0 | -242705 USD, -30001 EUR, -93955 PLN |
| stop | 82237 | 0 / 82237 | -14.536% | -219.29 | 0 | -8194857 USD, -844077 EUR, -2914993 PLN |
| sygnał | 6251 | 0 / 6251 | -9.283% | -54.44 | 0 | -389654 USD, -33825 EUR, -156792 PLN |

### Akcje USA: tydzień wyników spółki a reszta
| okres | transakcji | zysk / strata | średnio | t | strata→zysk | suma |
|---|---|---|---|---|---|---|
| poza wynikami | 24719 | 9940 / 14779 | -1.615% | -6.97 | 9467 | -399329 USD |
| tydzień wyników | 2250 | 902 / 1348 | +0.852% | 0.9 | 843 | +19170 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| D1 trzy dni w jedną stronę | CFD | 1918 | +0.081 pkt % | 0.53 | nie |
| D1 trzy dni w jedną stronę | kupno | 894 | +0.172 pkt % | 0.72 | nie |
| D1 trzy dni w jedną stronę | opcja | 1918 | -1.968 pkt % | -0.96 | nie |
| D2 trend SMA20/50 | CFD | 279 | +1.743 pkt % | 2.48 | tak |
| D2 trend SMA20/50 | kupno | 137 | +2.450 pkt % | 2.46 | tak |
| D2 trend SMA20/50 | opcja | 279 | +24.546 pkt % | 2.26 | tak |
| D3 RSI(2) skrajny | CFD | 2088 | +0.243 pkt % | 1.88 | nie |
| D3 RSI(2) skrajny | kupno | 966 | +0.533 pkt % | 2.59 | tak |
| D3 RSI(2) skrajny | opcja | 2088 | +4.124 pkt % | 2.45 | tak |
| H1 przecięcie średnich | CFD | 9711 | +0.026 pkt % | 1.11 | nie |
| H1 przecięcie średnich | kupno | 4845 | +0.032 pkt % | 0.94 | nie |
| H1 przecięcie średnich | opcja | 9711 | +0.490 pkt % | 0.7 | nie |
| H2 RSI odbicie | CFD | 4761 | +0.020 pkt % | 0.59 | nie |
| H2 RSI odbicie | kupno | 2311 | -0.039 pkt % | -0.75 | nie |
| H2 RSI odbicie | opcja | 4761 | +3.351 pkt % | 3.44 | tak |
| H3 wybicie 20 świec | CFD | 17231 | +0.009 pkt % | 0.62 | nie |
| H3 wybicie 20 świec | kupno | 9047 | +0.009 pkt % | 0.47 | nie |
| H3 wybicie 20 świec | opcja | 17231 | +0.018 pkt % | 0.05 | nie |
| H4 kup i sprzedaj naraz | CFD | 31997 | -0.011 pkt % | -0.91 | nie |
| H4 kup i sprzedaj naraz | kupno | 16017 | +0.007 pkt % | 0.42 | nie |
| H4 kup i sprzedaj naraz | opcja | 31997 | +0.832 pkt % | 2.45 | tak |
| H5 powrót do średniej | CFD | 9119 | +0.020 pkt % | 0.86 | nie |
| H5 powrót do średniej | kupno | 4598 | +0.017 pkt % | 0.52 | nie |
| H5 powrót do średniej | opcja | 9119 | +2.136 pkt % | 3.33 | tak |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- D1 trzy dni w jedną stronę | CFD: **zaszkodził**
- D1 trzy dni w jedną stronę | kupno: **bez znaczenia**
- D1 trzy dni w jedną stronę | opcja: **zaszkodził**
- D2 trend SMA20/50 | CFD: **bez znaczenia**
- D2 trend SMA20/50 | kupno: **pomógł** (bije losowanie)
- D2 trend SMA20/50 | opcja: **pomógł** (bije losowanie)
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