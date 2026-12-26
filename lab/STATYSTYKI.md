# Laboratorium na papierze: stan na 2026-12-26 13:24 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 47, na zysk: 20, na stratę: 27; pozycji, które były na minusie i zamknęły się na plusie: 20.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec | 12 | 6 / 6 | -0.583% | -2,09…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz | 32 | 12 / 20 | -1.356% | -5,04…+2,33% | -0.72 | 24% | 12 | -434 USD |
| H5 powrót do średniej | 3 | 2 / 1 | +2.264% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 20 | 11 / 9 | +0.057% | -0,51…+0,62% | 0.2 | 58% | 11 | +11 USD |
| kupno | 7 | 0 / 7 | -2.016% | -2,63…-1,40% | -6.44 | <1% | 0 | -141 USD |
| opcja | 20 | 9 / 11 | -1.531% | -7,54…+4,48% | -0.5 | 31% | 9 | -306 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 47 | 20 / 27 | -0.927% | -3,47…+1,62% | -0.71 | 24% | 20 | -436 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 13 | 10 / 3 | +0.691% | +0,14…+1,24% | 2.46 | >99% | 10 | +90 USD |
| CFD · wzrost | 7 | 1 / 6 | -1.119% | -1,73…-0,51% | -3.58 | <1% | 1 | -78 USD |
| kupno · wzrost | 7 | 0 / 7 | -2.016% | -2,63…-1,40% | -6.44 | <1% | 0 | -141 USD |
| opcja · spadek | 13 | 8 / 5 | +5.120% | -0,84…+11,08% | 1.68 | 95% | 8 | +666 USD |
| opcja · wzrost | 7 | 1 / 6 | -13.883% | -20,59…-7,18% | -4.06 | <1% | 1 | -972 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · krypto | 12 | 6 / 6 | -0.583% | -2,09…+0,92% | -0.76 | 22% | 6 | -70 USD |
| H4 kup i sprzedaj naraz · krypto | 32 | 12 / 20 | -1.356% | -5,04…+2,33% | -0.72 | 24% | 12 | -434 USD |
| H5 powrót do średniej · krypto | 3 | 2 / 1 | +2.264% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 7 | 3 / 4 | -0.339% | -7,64…+6,96% | -0.09 | 46% | 3 | -24 USD |
| trend spadkowy | 40 | 17 / 23 | -1.030% | -3,78…+1,72% | -0.74 | 23% | 17 | -412 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 5 / 5 | -0.504% | -2,29…+1,28% | -0.55 | 29% | 5 | -50 USD |
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | -0.081% | -10,63…+10,47% | -0.02 | 49% | 2 | -4 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 27 | 10 / 17 | -1.592% | -5,59…+2,40% | -0.78 | 22% | 10 | -430 USD |
| H5 powrót do średniej · trend spadkowy | 3 | 2 / 1 | +2.264% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| koszty | 5 | 0 / 5 | -1.221% | -2,54…+0,10% | -1.81 | 4% | 0 | -61 USD |
| stop | 20 | 0 / 20 | -7.074% | -10,34…-3,81% | -4.25 | <1% | 0 | -1415 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H3 wybicie 20 świec | CFD | 4 | -0.011 pkt % | -0.02 | nie |
| H3 wybicie 20 świec | opcja | 4 | -0.165 pkt % | -0.03 | nie |
| H4 kup i sprzedaj naraz | CFD | 3 | +0.928 pkt % | 1.01 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.022 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 3 | +9.910 pkt % | 0.97 | nie |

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
| BTC-USD | kupno | wzrost | 49864.1797 | 49213.0586 | -1.51% (-15 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49213.0586 | -1.62% (-16 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49213.0586 | +0.99% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1572.3 | -1.18% (-12 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1572.3 | -1.29% (-13 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1572.3 | +0.66% (+7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.96 | -2.39% (-24 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.96 | -2.50% (-25 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.96 | +1.87% (+19 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8028 | -2.09% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8028 | -2.21% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8028 | +1.58% (+16 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 465.57 | -0.54% (-5 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 465.57 | -0.65% (-7 USD) |
| BNB-USD | CFD | spadek | 467.17 | 465.57 | +0.03% (+0 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0491 | -2.51% (-25 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0491 | -2.62% (-26 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0491 | +2.00% (+20 USD) |
- Suma długich w USD: -140

To nie jest porada inwestycyjna.