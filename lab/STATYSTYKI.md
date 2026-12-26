# Laboratorium na papierze: stan na 2026-12-26 12:22 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 45, na zysk: 16, na stratę: 29; pozycji, które były na minusie i zamknęły się na plusie: 16.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec | 12 | 6 / 6 | -0.569% | -2,04…+0,90% | -0.76 | 22% | 6 | -68 USD |
| H4 kup i sprzedaj naraz | 30 | 8 / 22 | -2.706% | -6,60…+1,19% | -1.36 | 9% | 8 | -812 USD |
| H5 powrót do średniej | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 19 | 9 / 10 | -0.119% | -0,71…+0,47% | -0.4 | 34% | 9 | -23 USD |
| kupno | 7 | 0 / 7 | -2.016% | -2,63…-1,40% | -6.45 | <1% | 0 | -141 USD |
| opcja | 19 | 7 / 12 | -3.412% | -9,67…+2,84% | -1.07 | 14% | 7 | -648 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 45 | 16 / 29 | -1.805% | -4,46…+0,85% | -1.33 | 9% | 16 | -812 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 12 | 8 / 4 | +0.464% | -0,21…+1,14% | 1.35 | 91% | 8 | +56 USD |
| CFD · wzrost | 7 | 1 / 6 | -1.119% | -1,73…-0,51% | -3.59 | <1% | 1 | -78 USD |
| kupno · wzrost | 7 | 0 / 7 | -2.016% | -2,63…-1,40% | -6.45 | <1% | 0 | -141 USD |
| opcja · spadek | 12 | 6 / 6 | +2.672% | -4,54…+9,89% | 0.73 | 77% | 6 | +321 USD |
| opcja · wzrost | 7 | 1 / 6 | -13.842% | -20,52…-7,16% | -4.06 | <1% | 1 | -969 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · krypto | 12 | 6 / 6 | -0.569% | -2,04…+0,90% | -0.76 | 22% | 6 | -68 USD |
| H4 kup i sprzedaj naraz · krypto | 30 | 8 / 22 | -2.706% | -6,60…+1,19% | -1.36 | 9% | 8 | -812 USD |
| H5 powrót do średniej · krypto | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 7 | 3 / 4 | -0.330% | -7,69…+7,03% | -0.09 | 46% | 3 | -23 USD |
| trend spadkowy | 38 | 13 / 25 | -2.076% | -4,94…+0,79% | -1.42 | 8% | 13 | -789 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.998% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 10 | 5 / 5 | -0.483% | -2,23…+1,26% | -0.54 | 29% | 5 | -48 USD |
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | -0.063% | -10,69…+10,56% | -0.01 | 50% | 2 | -3 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 25 | 6 / 19 | -3.234% | -7,47…+1,00% | -1.5 | 7% | 6 | -809 USD |
| H5 powrót do średniej · trend spadkowy | 3 | 2 / 1 | +2.265% | -1,64…+6,17% | 1.14 | 87% | 2 | +68 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| koszty | 5 | 0 / 5 | -1.143% | -2,35…+0,06% | -1.86 | 3% | 0 | -57 USD |
| stop | 22 | 0 / 22 | -7.272% | -10,41…-4,14% | -4.54 | <1% | 0 | -1600 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H3 wybicie 20 świec | CFD | 4 | -0.005 pkt % | -0.01 | nie |
| H3 wybicie 20 świec | opcja | 4 | -0.106 pkt % | -0.02 | nie |
| H4 kup i sprzedaj naraz | CFD | 4 | +0.687 pkt % | 0.98 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.013 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 4 | +7.118 pkt % | 0.91 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49240.2617 | -1.44% (-14 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49240.2617 | -1.55% (-16 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49240.2617 | +0.93% (+9 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1572.05 | -1.18% (-12 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1572.05 | -1.29% (-13 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1572.05 | +0.67% (+7 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.96 | -2.39% (-24 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.96 | -2.50% (-25 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.96 | +1.87% (+19 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8034 | -2.01% (-20 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8034 | -2.12% (-21 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8034 | +1.50% (+15 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 465.63 | -0.59% (-6 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 465.63 | -0.70% (-7 USD) |
| BNB-USD | CFD | spadek | 467.44 | 465.63 | +0.08% (+1 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0492 | -2.35% (-23 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0492 | -2.46% (-25 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0492 | +1.84% (+18 USD) |
- Suma długich w USD: -137

To nie jest porada inwestycyjna.