# Laboratorium na papierze: stan na 2026-12-27 02:20 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 99, na zysk: 34, na stratę: 65; pozycji, które były na minusie i zamknęły się na plusie: 34.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 9 | 0 / 9 | -8.097% | -13,50…-2,70% | -2.94 | <1% | 0 | -729 USD |
| H3 wybicie 20 świec | 14 | 6 / 8 | -1.307% | -3,20…+0,58% | -1.35 | 9% | 6 | -183 USD |
| H4 kup i sprzedaj naraz | 58 | 24 / 34 | -1.236% | -3,52…+1,05% | -1.06 | 14% | 24 | -717 USD |
| H5 powrót do średniej | 18 | 4 / 14 | -1.713% | -3,74…+0,31% | -1.66 | 5% | 4 | -308 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 40 | 17 / 23 | -0.136% | -0,48…+0,20% | -0.78 | 22% | 17 | -55 USD |
| kupno | 19 | 2 / 17 | -1.217% | -1,67…-0,77% | -5.34 | <1% | 2 | -231 USD |
| opcja | 40 | 15 / 25 | -4.127% | -7,82…-0,44% | -2.19 | 1% | 15 | -1651 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 19 | 9 / 10 | -0.217% | -0,67…+0,23% | -0.95 | 17% | 2 | -41 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 99 | 34 / 65 | -1.956% | -3,49…-0,42% | -2.5 | <1% | 34 | -1937 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 21 | 10 / 11 | +0.035% | -0,47…+0,54% | 0.13 | 55% | 10 | +7 USD |
| CFD · wzrost | 19 | 7 / 12 | -0.325% | -0,77…+0,12% | -1.43 | 8% | 7 | -62 USD |
| kupno · wzrost | 19 | 2 / 17 | -1.217% | -1,67…-0,77% | -5.34 | <1% | 2 | -231 USD |
| opcja · spadek | 21 | 8 / 13 | -2.336% | -7,97…+3,30% | -0.81 | 21% | 8 | -491 USD |
| opcja · wzrost | 19 | 7 / 12 | -6.107% | -10,74…-1,48% | -2.59 | <1% | 7 | -1160 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 9 | 0 / 9 | -8.097% | -13,50…-2,70% | -2.94 | <1% | 0 | -729 USD |
| H3 wybicie 20 świec · krypto | 14 | 6 / 8 | -1.307% | -3,20…+0,58% | -1.35 | 9% | 6 | -183 USD |
| H4 kup i sprzedaj naraz · krypto | 58 | 24 / 34 | -1.236% | -3,52…+1,05% | -1.06 | 14% | 24 | -717 USD |
| H5 powrót do średniej · krypto | 18 | 4 / 14 | -1.713% | -3,74…+0,31% | -1.66 | 5% | 4 | -308 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 50 | 17 / 33 | -2.321% | -4,58…-0,06% | -2.02 | 2% | 17 | -1161 USD |
| trend spadkowy | 49 | 17 / 32 | -1.584% | -3,67…+0,50% | -1.49 | 7% | 17 | -776 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · panika | 7 | 0 / 7 | -8.313% | -14,82…-1,80% | -2.5 | <1% | 0 | -582 USD |
| H1 przecięcie średnich · trend spadkowy | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · panika | 6 | 3 / 3 | -0.614% | -2,07…+0,84% | -0.83 | 20% | 3 | -37 USD |
| H3 wybicie 20 świec · trend spadkowy | 8 | 3 / 5 | -1.826% | -5,01…+1,36% | -1.12 | 13% | 3 | -146 USD |
| H4 kup i sprzedaj naraz · panika | 28 | 12 / 16 | -1.085% | -4,47…+2,30% | -0.63 | 26% | 12 | -304 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 30 | 12 / 18 | -1.376% | -4,53…+1,77% | -0.86 | 19% | 12 | -413 USD |
| H5 powrót do średniej · panika | 9 | 2 / 7 | -2.645% | -5,99…+0,69% | -1.55 | 6% | 2 | -238 USD |
| H5 powrót do średniej · trend spadkowy | 9 | 2 / 7 | -0.782% | -3,12…+1,56% | -0.66 | 25% | 2 | -70 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 10 | 0 / 10 | -5.676% | -9,28…-2,07% | -3.09 | <1% | 0 | -568 USD |
| koszty | 21 | 0 / 21 | -1.696% | -2,67…-0,72% | -3.4 | <1% | 0 | -356 USD |
| stop | 30 | 0 / 30 | -7.204% | -9,87…-4,54% | -5.3 | <1% | 0 | -2161 USD |
| sygnał | 4 | 0 / 4 | -8.475% | -17,01…+0,06% | -1.95 | 3% | 0 | -339 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 2 | +0.172 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 2 | +0.397 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 6 | +0.351 pkt % | 1.46 | nie |
| H3 wybicie 20 świec | opcja | 6 | +3.871 pkt % | 1.54 | nie |
| H4 kup i sprzedaj naraz | CFD | 14 | +0.539 pkt % | 1.33 | nie |
| H4 kup i sprzedaj naraz | kupno | 8 | +0.620 pkt % | 1.19 | nie |
| H4 kup i sprzedaj naraz | opcja | 14 | +6.687 pkt % | 1.55 | nie |
| H5 powrót do średniej | CFD | 4 | +0.381 pkt % | 0.7 | nie |
| H5 powrót do średniej | kupno | 4 | +0.383 pkt % | 0.7 | nie |
| H5 powrót do średniej | opcja | 4 | +3.357 pkt % | 0.72 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 49240.3281 | -1.45% (-15 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49240.3281 | -1.58% (-16 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49240.3281 | +0.93% (+9 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1578.95 | -0.76% (-8 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1578.95 | -0.88% (-9 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1578.95 | +0.23% (+2 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.79 | -2.66% (-27 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.79 | -2.79% (-28 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.79 | +2.14% (+21 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.802 | -2.19% (-22 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.802 | -2.32% (-23 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.802 | +1.67% (+17 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 466.5 | -0.34% (-3 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 466.5 | -0.47% (-5 USD) |
| BNB-USD | CFD | spadek | 467.17 | 466.5 | -0.18% (-2 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0486 | -3.56% (-36 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0486 | -3.69% (-37 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0486 | +3.04% (+30 USD) |
- Suma długich w USD: -149

To nie jest porada inwestycyjna.