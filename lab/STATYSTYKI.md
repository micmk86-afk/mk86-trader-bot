# Laboratorium na papierze: stan na 2026-12-26 04:30 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 18, na zysk: 0, na stratę: 18; pozycji, które były na minusie i zamknęły się na plusie: 0.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz | 18 | 0 / 18 | -6.666% | -3.64 | <1% | 0 | -1200 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD | 6 | 0 / 6 | -1.428% | -26.13 | <1% | 0 | -86 USD |
| kupno | 6 | 0 / 6 | -1.325% | -24.33 | <1% | 0 | -80 USD |
| opcja | 6 | 0 / 6 | -17.244% | -20.94 | <1% | 0 | -1035 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| krypto | 18 | 0 / 18 | -6.666% | -3.64 | <1% | 0 | -1200 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD · wzrost | 6 | 0 / 6 | -1.428% | -26.13 | <1% | 0 | -86 USD |
| kupno · wzrost | 6 | 0 / 6 | -1.325% | -24.33 | <1% | 0 | -80 USD |
| opcja · wzrost | 6 | 0 / 6 | -17.244% | -20.94 | <1% | 0 | -1035 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · krypto | 18 | 0 / 18 | -6.666% | -3.64 | <1% | 0 | -1200 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| panika | 9 | 0 / 9 | -6.761% | -2.52 | <1% | 0 | -609 USD |
| trend spadkowy | 9 | 0 / 9 | -6.570% | -2.47 | <1% | 0 | -591 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · panika | 9 | 0 / 9 | -6.761% | -2.52 | <1% | 0 | -609 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 9 | 0 / 9 | -6.570% | -2.47 | <1% | 0 | -591 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| stop | 18 | 0 / 18 | -6.666% | -3.64 | <1% | 0 | -1200 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H4 kup i sprzedaj naraz | CFD | 2 | +0.045 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 2 | +0.046 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | +0.165 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H4 kup i sprzedaj naraz | CFD: **zaszkodził**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **zaszkodził**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 48983.1094 | -1.97% (-20 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 48983.1094 | -2.07% (-21 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 48983.1094 | +1.46% (+15 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1561.58 | -1.85% (-19 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1561.58 | -1.96% (-20 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1561.58 | +1.35% (+13 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.92 | -2.45% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.92 | -2.55% (-26 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.92 | +1.95% (+19 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8033 | -2.03% (-20 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8033 | -2.14% (-21 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8033 | +1.53% (+15 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 461.05 | -1.51% (-15 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 461.05 | -1.61% (-16 USD) |
| BNB-USD | CFD | spadek | 467.17 | 461.05 | +1.01% (+10 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0493 | -2.09% (-21 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0493 | -2.19% (-22 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0493 | +1.59% (+16 USD) |
- Suma długich w USD: -155

To nie jest porada inwestycyjna.