# Laboratorium na papierze: stan na 2026-12-26 05:16 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 26, na zysk: 8, na stratę: 18; pozycji, które były na minusie i zamknęły się na plusie: 8.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz | 26 | 8 / 18 | -1.582% | -0.73 | 23% | 8 | -411 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD | 10 | 4 / 6 | -0.115% | -0.21 | 42% | 4 | -11 USD |
| kupno | 6 | 0 / 6 | -1.325% | -24.33 | <1% | 0 | -80 USD |
| opcja | 10 | 4 / 6 | -3.204% | -0.56 | 29% | 4 | -320 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| krypto | 26 | 8 / 18 | -1.582% | -0.73 | 23% | 8 | -411 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD · spadek | 4 | 4 / 0 | +1.856% | 12.92 | >99% | 4 | +74 USD |
| CFD · wzrost | 6 | 0 / 6 | -1.428% | -26.13 | <1% | 0 | -86 USD |
| kupno · wzrost | 6 | 0 / 6 | -1.325% | -24.33 | <1% | 0 | -80 USD |
| opcja · spadek | 4 | 4 / 0 | +17.858% | 14.99 | >99% | 4 | +714 USD |
| opcja · wzrost | 6 | 0 / 6 | -17.245% | -20.95 | <1% | 0 | -1035 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · krypto | 26 | 8 / 18 | -1.582% | -0.73 | 23% | 8 | -411 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| panika | 13 | 4 / 9 | -1.484% | -0.46 | 32% | 4 | -193 USD |
| trend spadkowy | 13 | 4 / 9 | -1.680% | -0.55 | 29% | 4 | -218 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · panika | 13 | 4 / 9 | -1.484% | -0.46 | 32% | 4 | -193 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 13 | 4 / 9 | -1.680% | -0.55 | 29% | 4 | -218 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| stop | 18 | 0 / 18 | -6.666% | -3.64 | <1% | 0 | -1200 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H4 kup i sprzedaj naraz | CFD | 4 | +0.029 pkt % | 1.73 | nie |
| H4 kup i sprzedaj naraz | kupno | 3 | +0.038 pkt % | 2.0 | nie |
| H4 kup i sprzedaj naraz | opcja | 4 | +0.219 pkt % | 1.51 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49049.8984 | -1.83% (-18 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49049.8984 | -1.94% (-19 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49049.8984 | +1.33% (+13 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1559.9 | -1.96% (-20 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1559.9 | -2.06% (-21 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1559.9 | +1.45% (+15 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.86 | -2.55% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.86 | -2.65% (-27 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.86 | +2.04% (+20 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8021 | -2.18% (-22 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8021 | -2.28% (-23 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8021 | +1.68% (+17 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 461.02 | -1.52% (-15 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 461.02 | -1.62% (-16 USD) |
| BNB-USD | CFD | spadek | 467.17 | 461.02 | +1.01% (+10 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0492 | -2.23% (-22 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0492 | -2.33% (-23 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0492 | +1.73% (+17 USD) |
- Suma długich w USD: -159

To nie jest porada inwestycyjna.