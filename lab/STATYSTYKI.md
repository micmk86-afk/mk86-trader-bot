# Laboratorium na papierze: stan na 2026-12-26 22:35 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 94, na zysk: 34, na stratę: 60; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 9 | 0 / 9 | -8.095% | -13,49…-2,70% | -2.94 | <1% | 0 | -729 USD |
| H3 wybicie 20 świec | 14 | 6 / 8 | -1.312% | -3,20…+0,57% | -1.36 | 9% | 6 | -184 USD |
| H4 kup i sprzedaj naraz | 56 | 24 / 32 | -1.120% | -3,47…+1,23% | -0.93 | 18% | 24 | -627 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.886% | -2,59…+0,82% | -1.02 | 15% | 4 | -133 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 38 | 17 / 21 | -0.101% | -0,46…+0,25% | -0.56 | 29% | 17 | -38 USD |
| kupno | 18 | 2 / 16 | -1.169% | -1,63…-0,71% | -4.96 | <1% | 2 | -210 USD |
| opcja | 38 | 15 / 23 | -3.747% | -7,58…+0,08% | -1.92 | 3% | 15 | -1424 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 18 | 9 / 9 | -0.169% | -0,63…+0,29% | -0.72 | 24% | 2 | -30 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 94 | 34 / 60 | -1.779% | -3,36…-0,20% | -2.2 | 1% | 34 | -1673 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 20 | 10 / 10 | +0.057% | -0,47…+0,59% | 0.21 | 58% | 10 | +12 USD |
| CFD · wzrost | 18 | 7 / 11 | -0.277% | -0,74…+0,18% | -1.18 | 12% | 7 | -50 USD |
| kupno · wzrost | 18 | 2 / 16 | -1.169% | -1,63…-0,71% | -4.96 | <1% | 2 | -210 USD |
| opcja · spadek | 20 | 8 / 12 | -2.032% | -7,91…+3,84% | -0.68 | 25% | 8 | -406 USD |
| opcja · wzrost | 18 | 7 / 11 | -5.652% | -10,45…-0,85% | -2.31 | 1% | 7 | -1017 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 9 | 0 / 9 | -8.095% | -13,49…-2,70% | -2.94 | <1% | 0 | -729 USD |
| H3 wybicie 20 świec · krypto | 14 | 6 / 8 | -1.312% | -3,20…+0,57% | -1.36 | 9% | 6 | -184 USD |
| H4 kup i sprzedaj naraz · krypto | 56 | 24 / 32 | -1.120% | -3,47…+1,23% | -0.93 | 18% | 24 | -627 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.886% | -2,59…+0,82% | -1.02 | 15% | 4 | -133 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 20 | 8 / 12 | -2.411% | -6,22…+1,39% | -1.24 | 11% | 8 | -482 USD |
| trend spadkowy | 74 | 26 / 48 | -1.608% | -3,35…+0,13% | -1.81 | 4% | 26 | -1190 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 5 | 0 / 5 | -7.793% | -15,61…+0,02% | -1.95 | 3% | 0 | -390 USD |
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -8.473% | -17,01…+0,06% | -1.95 | 3% | 0 | -339 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.983% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 12 | 5 / 7 | -1.367% | -3,57…+0,83% | -1.22 | 11% | 5 | -164 USD |
| H4 kup i sprzedaj naraz · panika | 10 | 5 / 5 | -0.993% | -7,21…+5,22% | -0.31 | 38% | 5 | -99 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 46 | 19 / 27 | -1.148% | -3,70…+1,41% | -0.88 | 19% | 19 | -528 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.880% | -0,72…+2,48% | 1.08 | 86% | 2 | +26 USD |
| H5 powrót do średniej · trend spadkowy | 12 | 2 / 10 | -1.328% | -3,37…+0,72% | -1.27 | 10% | 2 | -159 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 8 | 0 / 8 | -5.944% | -10,21…-1,68% | -2.73 | <1% | 0 | -476 USD |
| koszty | 21 | 0 / 21 | -1.698% | -2,68…-0,72% | -3.4 | <1% | 0 | -357 USD |
| stop | 27 | 0 / 27 | -7.349% | -10,21…-4,49% | -5.04 | <1% | 0 | -1984 USD |
| sygnał | 4 | 0 / 4 | -8.473% | -17,01…+0,06% | -1.95 | 3% | 0 | -339 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.172 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.397 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 7 | +0.301 pkt % | 1.44 | nie |
| H3 wybicie 20 świec | opcja | 7 | +3.312 pkt % | 1.51 | nie |
| H4 kup i sprzedaj naraz | CFD | 12 | +0.544 pkt % | 1.21 | nie |
| H4 kup i sprzedaj naraz | kupno | 8 | +0.439 pkt % | 0.85 | nie |
| H4 kup i sprzedaj naraz | opcja | 12 | +6.891 pkt % | 1.43 | nie |
| H5 powrót do średniej | CFD | 1 | -0.214 pkt % | 0 | nie |
| H5 powrót do średniej | kupno | 1 | -0.213 pkt % | 0 | nie |
| H5 powrót do średniej | opcja | 1 | -2.775 pkt % | 0 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 49185.0312 | -1.56% (-16 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49185.0312 | -1.68% (-17 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49185.0312 | +1.04% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1572.34 | -1.17% (-12 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1572.34 | -1.30% (-13 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1572.34 | +0.65% (+7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.9 | -2.48% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.9 | -2.61% (-26 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.9 | +1.96% (+20 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.803 | -2.07% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.803 | -2.19% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.803 | +1.55% (+15 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 465.42 | -0.57% (-6 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 465.42 | -0.70% (-7 USD) |
| BNB-USD | CFD | spadek | 467.17 | 465.42 | +0.05% (+1 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0489 | -2.93% (-29 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0489 | -3.05% (-30 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0489 | +2.40% (+24 USD) |
- Suma długich w USD: -147

To nie jest porada inwestycyjna.