# Laboratorium na papierze: stan na 2026-12-26 11:09 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 43, na zysk: 16, na stratę: 27; pozycji, które były na minusie i zamknęły się na plusie: 16.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec | 12 | 6 / 6 | -0.583% | -2,08…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz | 28 | 8 / 20 | -2.340% | -6,43…+1,75% | -1.12 | 13% | 8 | -655 USD |
| H5 powrót do średniej | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 18 | 9 / 9 | -0.059% | -0,67…+0,55% | -0.19 | 42% | 9 | -11 USD |
| kupno | 7 | 0 / 7 | -2.016% | -2,63…-1,40% | -6.44 | <1% | 0 | -141 USD |
| opcja | 18 | 7 / 11 | -2.808% | -9,31…+3,69% | -0.85 | 20% | 7 | -505 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 43 | 16 / 27 | -1.528% | -4,25…+1,19% | -1.1 | 14% | 16 | -657 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 11 | 8 / 3 | +0.615% | -0,05…+1,28% | 1.82 | 97% | 8 | +68 USD |
| CFD · wzrost | 7 | 1 / 6 | -1.119% | -1,73…-0,51% | -3.58 | <1% | 1 | -78 USD |
| kupno · wzrost | 7 | 0 / 7 | -2.016% | -2,63…-1,40% | -6.44 | <1% | 0 | -141 USD |
| opcja · spadek | 11 | 6 / 5 | +4.241% | -2,92…+11,40% | 1.16 | 88% | 6 | +467 USD |
| opcja · wzrost | 7 | 1 / 6 | -13.884% | -20,59…-7,18% | -4.06 | <1% | 1 | -972 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · krypto | 12 | 6 / 6 | -0.583% | -2,08…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz · krypto | 28 | 8 / 20 | -2.340% | -6,43…+1,75% | -1.12 | 13% | 8 | -655 USD |
| H5 powrót do średniej · krypto | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 7 | 3 / 4 | -0.339% | -7,64…+6,96% | -0.09 | 46% | 3 | -24 USD |
| trend spadkowy | 36 | 13 / 23 | -1.760% | -4,72…+1,20% | -1.16 | 12% | 13 | -633 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 5 / 5 | -0.503% | -2,29…+1,29% | -0.55 | 29% | 5 | -50 USD |
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | -0.081% | -10,63…+10,47% | -0.02 | 49% | 2 | -4 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 23 | 6 / 17 | -2.831% | -7,35…+1,68% | -1.23 | 11% | 6 | -651 USD |
| H5 powrót do średniej · trend spadkowy | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| koszty | 5 | 0 / 5 | -1.221% | -2,54…+0,10% | -1.81 | 4% | 0 | -61 USD |
| stop | 20 | 0 / 20 | -7.220% | -10,55…-3,89% | -4.25 | <1% | 0 | -1444 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H3 wybicie 20 świec | CFD | 4 | -0.637 pkt % | -0.99 | nie |
| H3 wybicie 20 świec | opcja | 4 | -6.886 pkt % | -0.96 | nie |
| H4 kup i sprzedaj naraz | CFD | 4 | +0.683 pkt % | 0.98 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.022 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 4 | +7.078 pkt % | 0.91 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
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
| BTC-USD | kupno | wzrost | 49864.1797 | 49342.6094 | -1.25% (-12 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49342.6094 | -1.36% (-14 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49342.6094 | +0.74% (+7 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1573.26 | -1.12% (-11 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1573.26 | -1.23% (-12 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1573.26 | +0.61% (+6 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.15 | -2.08% (-21 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.15 | -2.19% (-22 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.15 | +1.57% (+16 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8053 | -1.79% (-18 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8053 | -1.90% (-19 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8053 | +1.28% (+13 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 465.85 | -0.48% (-5 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 465.85 | -0.59% (-6 USD) |
| BNB-USD | CFD | spadek | 467.17 | 465.85 | -0.03% (-0 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0494 | -1.89% (-19 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0494 | -2.00% (-20 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0494 | +1.38% (+14 USD) |
- Suma długich w USD: -123

To nie jest porada inwestycyjna.