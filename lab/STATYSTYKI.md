# Laboratorium na papierze: stan na 2026-12-26 15:36 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 54, na zysk: 22, na stratę: 32; pozycji, które były na minusie i zamknęły się na plusie: 22.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec | 12 | 6 / 6 | -0.584% | -2,09…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz | 34 | 12 / 22 | -1.809% | -5,38…+1,77% | -0.99 | 16% | 12 | -615 USD |
| H5 powrót do średniej | 6 | 4 / 2 | +1.573% | -0,41…+3,56% | 1.55 | 94% | 4 | +94 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 23 | 12 / 11 | -0.028% | -0,54…+0,48% | -0.11 | 46% | 12 | -7 USD |
| kupno | 8 | 0 / 8 | -1.806% | -2,48…-1,13% | -5.27 | <1% | 0 | -144 USD |
| opcja | 23 | 10 / 13 | -2.550% | -8,02…+2,92% | -0.91 | 18% | 10 | -586 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 8 | 2 / 6 | -0.806% | -1,48…-0,13% | -2.35 | <1% | 0 | -64 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 54 | 22 / 32 | -1.366% | -3,70…+0,97% | -1.15 | 13% | 22 | -737 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 15 | 10 / 5 | +0.442% | -0,14…+1,02% | 1.49 | 93% | 10 | +66 USD |
| CFD · wzrost | 8 | 2 / 6 | -0.910% | -1,58…-0,24% | -2.66 | <1% | 2 | -73 USD |
| kupno · wzrost | 8 | 0 / 8 | -1.806% | -2,48…-1,13% | -5.27 | <1% | 0 | -144 USD |
| opcja · spadek | 15 | 8 / 7 | +2.406% | -3,88…+8,70% | 0.75 | 77% | 8 | +361 USD |
| opcja · wzrost | 8 | 2 / 6 | -11.843% | -18,89…-4,79% | -3.29 | <1% | 2 | -947 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · krypto | 12 | 6 / 6 | -0.584% | -2,09…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz · krypto | 34 | 12 / 22 | -1.809% | -5,38…+1,77% | -0.99 | 16% | 12 | -615 USD |
| H5 powrót do średniej · krypto | 6 | 4 / 2 | +1.573% | -0,41…+3,56% | 1.55 | 94% | 4 | +94 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 12 | 5 / 7 | -1.487% | -6,45…+3,47% | -0.59 | 28% | 5 | -178 USD |
| trend spadkowy | 42 | 17 / 25 | -1.331% | -4,01…+1,35% | -0.97 | 17% | 17 | -559 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · trend spadkowy | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 5 / 5 | -0.504% | -2,29…+1,28% | -0.55 | 29% | 5 | -50 USD |
| H4 kup i sprzedaj naraz · panika | 7 | 2 / 5 | -2.646% | -11,26…+5,97% | -0.6 | 27% | 2 | -185 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 27 | 10 / 17 | -1.592% | -5,59…+2,40% | -0.78 | 22% | 10 | -430 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.882% | -0,72…+2,48% | 1.08 | 86% | 2 | +26 USD |
| H5 powrót do średniej · trend spadkowy | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| koszty | 6 | 0 / 6 | -1.074% | -2,19…+0,04% | -1.88 | 3% | 0 | -64 USD |
| stop | 22 | 0 / 22 | -7.254% | -10,38…-4,12% | -4.54 | <1% | 0 | -1596 USD |
| sygnał | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 1 | +0.354 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 1 | +2.297 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 3 | +0.545 pkt % | 1.99 | nie |
| H3 wybicie 20 świec | opcja | 3 | +5.720 pkt % | 1.94 | nie |
| H4 kup i sprzedaj naraz | CFD | 3 | +0.928 pkt % | 1.01 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.022 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 3 | +9.910 pkt % | 0.97 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | opcja: **bez znaczenia**
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**
- H5 powrót do średniej | CFD: **bez znaczenia**
- H5 powrót do średniej | kupno: **bez znaczenia**
- H5 powrót do średniej | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49289.2383 | -1.35% (-14 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49289.2383 | -1.47% (-15 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49289.2383 | +0.84% (+8 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1574.9399 | -1.01% (-10 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1574.9399 | -1.13% (-11 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1574.9399 | +0.50% (+5 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.07 | -2.21% (-22 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.07 | -2.32% (-23 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.07 | +1.69% (+17 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8045 | -1.89% (-19 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8045 | -2.00% (-20 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8045 | +1.37% (+14 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 465.63 | -0.53% (-5 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 465.63 | -0.64% (-6 USD) |
| BNB-USD | CFD | spadek | 467.17 | 465.63 | +0.02% (+0 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0493 | -2.15% (-22 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0493 | -2.26% (-23 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0493 | +1.64% (+16 USD) |
- Suma długich w USD: -129

To nie jest porada inwestycyjna.