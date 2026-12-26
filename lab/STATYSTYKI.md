# Laboratorium na papierze: stan na 2026-12-26 08:44 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN), bez przewalutowania.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 26, na zysk: 8, na stratę: 18; pozycji, które były na minusie i zamknęły się na plusie: 8.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz | 26 | 8 / 18 | -1.580% | -0.73 | 23% | 8 | -411 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD | 10 | 4 / 6 | -0.115% | -0.21 | 42% | 4 | -11 USD |
| kupno | 6 | 0 / 6 | -1.325% | -24.33 | <1% | 0 | -80 USD |
| opcja | 10 | 4 / 6 | -3.197% | -0.55 | 29% | 4 | -320 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| krypto | 26 | 8 / 18 | -1.580% | -0.73 | 23% | 8 | -411 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| CFD · spadek | 4 | 4 / 0 | +1.856% | 12.92 | >99% | 4 | +74 USD |
| CFD · wzrost | 6 | 0 / 6 | -1.428% | -26.13 | <1% | 0 | -86 USD |
| kupno · wzrost | 6 | 0 / 6 | -1.325% | -24.33 | <1% | 0 | -80 USD |
| opcja · spadek | 4 | 4 / 0 | +17.846% | 14.75 | >99% | 4 | +714 USD |
| opcja · wzrost | 6 | 0 / 6 | -17.226% | -21.03 | <1% | 0 | -1034 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · krypto | 26 | 8 / 18 | -1.580% | -0.73 | 23% | 8 | -411 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| panika | 5 | 2 / 3 | +0.117% | 0.02 | 51% | 2 | +6 USD |
| trend spadkowy | 21 | 6 / 15 | -1.983% | -0.82 | 21% | 6 | -417 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | +0.117% | 0.02 | 51% | 2 | +6 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 21 | 6 / 15 | -1.983% | -0.82 | 21% | 6 | -417 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|
| stop | 18 | 0 / 18 | -6.660% | -3.64 | <1% | 0 | -1199 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H4 kup i sprzedaj naraz | CFD | 2 | +0.009 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.022 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | -0.292 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49864.1797 | 49193.9883 | -1.54% (-15 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49193.9883 | -1.65% (-17 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49193.9883 | +1.04% (+10 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1566.49 | -1.54% (-15 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1566.49 | -1.65% (-17 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1566.49 | +1.04% (+10 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.87 | -2.53% (-25 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.87 | -2.64% (-26 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.87 | +2.03% (+20 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.8046 | -1.87% (-19 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.8046 | -1.98% (-20 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.8046 | +1.37% (+14 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 464.31 | -0.81% (-8 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 464.31 | -0.92% (-9 USD) |
| BNB-USD | CFD | spadek | 467.17 | 464.31 | +0.30% (+3 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0493 | -2.13% (-21 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0493 | -2.24% (-22 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0493 | +1.62% (+16 USD) |
- Suma długich w USD: -141

To nie jest porada inwestycyjna.