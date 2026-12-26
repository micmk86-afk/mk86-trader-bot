# Laboratorium na papierze: stan na 2026-12-26 14:53 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 52, na zysk: 22, na stratę: 30; pozycji, które były na minusie i zamknęły się na plusie: 22.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec | 12 | 6 / 6 | -0.584% | -2,09…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz | 32 | 12 / 20 | -1.356% | -5,04…+2,33% | -0.72 | 24% | 12 | -434 USD |
| H5 powrót do średniej | 6 | 4 / 2 | +1.573% | -0,41…+3,56% | 1.55 | 94% | 4 | +94 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 22 | 12 / 10 | +0.035% | -0,48…+0,56% | 0.13 | 55% | 12 | +8 USD |
| kupno | 8 | 0 / 8 | -1.806% | -2,48…-1,13% | -5.27 | <1% | 0 | -144 USD |
| opcja | 22 | 10 / 12 | -1.906% | -7,48…+3,67% | -0.67 | 25% | 10 | -419 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 8 | 2 / 6 | -0.806% | -1,48…-0,13% | -2.35 | <1% | 0 | -64 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 52 | 22 / 30 | -1.070% | -3,42…+1,28% | -0.89 | 19% | 22 | -556 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 14 | 10 / 4 | +0.574% | +0,02…+1,13% | 2.02 | 98% | 10 | +80 USD |
| CFD · wzrost | 8 | 2 / 6 | -0.910% | -1,58…-0,24% | -2.66 | <1% | 2 | -73 USD |
| kupno · wzrost | 8 | 0 / 8 | -1.806% | -2,48…-1,13% | -5.27 | <1% | 0 | -144 USD |
| opcja · spadek | 14 | 8 / 6 | +3.771% | -2,35…+9,89% | 1.21 | 89% | 8 | +528 USD |
| opcja · wzrost | 8 | 2 / 6 | -11.843% | -18,89…-4,79% | -3.29 | <1% | 2 | -947 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · krypto | 12 | 6 / 6 | -0.584% | -2,09…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz · krypto | 32 | 12 / 20 | -1.356% | -5,04…+2,33% | -0.72 | 24% | 12 | -434 USD |
| H5 powrót do średniej · krypto | 6 | 4 / 2 | +1.573% | -0,41…+3,56% | 1.55 | 94% | 4 | +94 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 10 | 5 / 5 | +0.028% | -4,99…+5,05% | 0.01 | 50% | 5 | +3 USD |
| trend spadkowy | 42 | 17 / 25 | -1.331% | -4,01…+1,35% | -0.97 | 17% | 17 | -559 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · trend spadkowy | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 5 / 5 | -0.504% | -2,29…+1,28% | -0.55 | 29% | 5 | -50 USD |
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | -0.081% | -10,63…+10,47% | -0.02 | 49% | 2 | -4 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 27 | 10 / 17 | -1.592% | -5,59…+2,40% | -0.78 | 22% | 10 | -430 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.882% | -0,72…+2,48% | 1.08 | 86% | 2 | +26 USD |
| H5 powrót do średniej · trend spadkowy | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| koszty | 6 | 0 / 6 | -1.074% | -2,19…+0,04% | -1.88 | 3% | 0 | -64 USD |
| stop | 20 | 0 / 20 | -7.074% | -10,34…-3,81% | -4.25 | <1% | 0 | -1415 USD |
| sygnał | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 1 | +0.354 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 1 | +2.296 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 5 | +0.166 pkt % | 0.34 | nie |
| H3 wybicie 20 świec | opcja | 5 | +1.822 pkt % | 0.34 | nie |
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
| BTC-USD | kupno | wzrost | 49864.1797 | 49405.5391 | -1.12% (-11 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49405.5391 | -1.23% (-12 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49405.5391 | +0.61% (+6 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1577.03 | -0.88% (-9 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1577.03 | -0.99% (-10 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1577.03 | +0.37% (+4 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.2 | -1.99% (-20 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.2 | -2.11% (-21 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.2 | +1.48% (+15 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8074 | -1.53% (-15 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8074 | -1.65% (-16 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8074 | +1.02% (+10 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 466.27 | -0.39% (-4 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 466.27 | -0.51% (-5 USD) |
| BNB-USD | CFD | spadek | 467.17 | 466.27 | -0.12% (-1 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0492 | -2.19% (-22 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0492 | -2.30% (-23 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0492 | +1.68% (+17 USD) |
- Suma długich w USD: -119

To nie jest porada inwestycyjna.