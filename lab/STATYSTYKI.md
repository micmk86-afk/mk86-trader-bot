# Laboratorium na papierze: stan na 2026-12-27 10:12 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 129, na zysk: 46, na stratę: 83; pozycji, które były na minusie i zamknęły się na plusie: 43.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 16 | 0 / 16 | -6.813% | -10,34…-3,29% | -3.79 | <1% | 0 | -1090 USD |
| H3 wybicie 20 świec | 20 | 8 / 12 | -2.136% | -4,30…+0,03% | -1.93 | 3% | 8 | -427 USD |
| H4 kup i sprzedaj naraz | 69 | 30 / 39 | -1.165% | -3,18…+0,85% | -1.13 | 13% | 27 | -804 USD |
| H5 powrót do średniej | 24 | 8 / 16 | -0.760% | -2,51…+0,99% | -0.85 | 20% | 8 | -182 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 53 | 23 / 30 | -0.135% | -0,41…+0,14% | -0.96 | 17% | 21 | -72 USD |
| kupno | 23 | 3 / 20 | -1.080% | -1,49…-0,67% | -5.22 | <1% | 3 | -248 USD |
| opcja | 53 | 20 / 33 | -4.119% | -7,15…-1,09% | -2.67 | <1% | 19 | -2183 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 23 | 12 / 11 | -0.080% | -0,48…+0,33% | -0.38 | 35% | 3 | -18 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 129 | 46 / 83 | -1.941% | -3,23…-0,66% | -2.96 | <1% | 43 | -2503 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 30 | 13 / 17 | -0.096% | -0,48…+0,29% | -0.49 | 31% | 11 | -29 USD |
| CFD · wzrost | 23 | 10 / 13 | -0.187% | -0,59…+0,22% | -0.91 | 18% | 10 | -43 USD |
| kupno · wzrost | 23 | 3 / 20 | -1.080% | -1,49…-0,67% | -5.22 | <1% | 3 | -248 USD |
| opcja · spadek | 30 | 10 / 20 | -4.018% | -8,24…+0,21% | -1.86 | 3% | 9 | -1206 USD |
| opcja · wzrost | 23 | 10 / 13 | -4.251% | -8,64…+0,14% | -1.9 | 3% | 10 | -978 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 16 | 0 / 16 | -6.813% | -10,34…-3,29% | -3.79 | <1% | 0 | -1090 USD |
| H3 wybicie 20 świec · krypto | 20 | 8 / 12 | -2.136% | -4,30…+0,03% | -1.93 | 3% | 8 | -427 USD |
| H4 kup i sprzedaj naraz · krypto | 69 | 30 / 39 | -1.165% | -3,18…+0,85% | -1.13 | 13% | 27 | -804 USD |
| H5 powrót do średniej · krypto | 24 | 8 / 16 | -0.760% | -2,51…+0,99% | -0.85 | 20% | 8 | -182 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 24 | 9 / 15 | -2.714% | -6,04…+0,61% | -1.6 | 5% | 8 | -651 USD |
| trend spadkowy | 105 | 37 / 68 | -1.764% | -3,15…-0,37% | -2.49 | <1% | 35 | -1852 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -7.790% | -13,89…-1,69% | -2.5 | <1% | 0 | -545 USD |
| H1 przecięcie średnich · trend spadkowy | 9 | 0 / 9 | -6.053% | -10,42…-1,68% | -2.72 | <1% | 0 | -545 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 18 | 7 / 11 | -2.264% | -4,67…+0,14% | -1.85 | 3% | 7 | -407 USD |
| H4 kup i sprzedaj naraz · panika | 12 | 6 / 6 | -0.940% | -6,08…+4,20% | -0.36 | 36% | 5 | -113 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 57 | 24 / 33 | -1.212% | -3,42…+1,00% | -1.08 | 14% | 22 | -691 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.882% | -0,72…+2,48% | 1.08 | 86% | 2 | +26 USD |
| H5 powrót do średniej · trend spadkowy | 21 | 6 / 15 | -0.995% | -2,97…+0,98% | -0.99 | 16% | 6 | -209 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 12 | 0 / 12 | -5.761% | -9,00…-2,52% | -3.49 | <1% | 0 | -691 USD |
| koszty | 28 | 0 / 28 | -2.004% | -3,06…-0,95% | -3.74 | <1% | 0 | -561 USD |
| stop | 36 | 0 / 36 | -7.316% | -9,71…-4,92% | -5.98 | <1% | 0 | -2634 USD |
| sygnał | 7 | 0 / 7 | -6.265% | -11,55…-0,98% | -2.33 | <1% | 0 | -439 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 6 | -0.220 pkt % | -0.67 | nie |
| H1 przecięcie średnich | kupno | 1 | +0.576 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 6 | -2.403 pkt % | -0.56 | nie |
| H3 wybicie 20 świec | CFD | 10 | +0.266 pkt % | 0.67 | nie |
| H3 wybicie 20 świec | opcja | 10 | +2.224 pkt % | 0.51 | nie |
| H4 kup i sprzedaj naraz | CFD | 22 | +0.411 pkt % | 1.56 | nie |
| H4 kup i sprzedaj naraz | kupno | 9 | -0.036 pkt % | -0.09 | nie |
| H4 kup i sprzedaj naraz | opcja | 22 | +5.195 pkt % | 1.83 | nie |
| H5 powrót do średniej | CFD | 8 | +0.626 pkt % | 2.5 | tak |
| H5 powrót do średniej | kupno | 8 | +0.626 pkt % | 2.5 | tak |
| H5 powrót do średniej | opcja | 8 | +6.936 pkt % | 2.7 | tak |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **zaszkodził**
- H1 przecięcie średnich | kupno: **bez znaczenia**
- H1 przecięcie średnich | opcja: **zaszkodził**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **zaszkodził**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49637.0508 | -0.66% (-7 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49637.0508 | -0.79% (-8 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49637.0508 | +0.12% (+1 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1592.11 | +0.07% (+1 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1592.11 | -0.06% (-1 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1592.11 | -0.60% (-6 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.26 | -1.90% (-19 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.26 | -2.03% (-20 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.26 | +1.36% (+14 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.805 | -1.83% (-18 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.805 | -1.96% (-20 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.805 | +1.29% (+13 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 469.29 | +0.25% (+3 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 469.29 | +0.12% (+1 USD) |
| BNB-USD | CFD | spadek | 467.17 | 469.29 | -0.79% (-8 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0487 | -3.24% (-32 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0487 | -3.38% (-34 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0487 | +2.71% (+27 USD) |
- Suma długich w USD: -113

To nie jest porada inwestycyjna.