# Laboratorium na papierze: stan na 2026-12-26 09:58 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 30, na zysk: 10, na stratę: 20; pozycji, które były na minusie i zamknęły się na plusie: 10.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec | 4 | 2 / 2 | -0.847% | -5,17…+3,48% | -0.38 | 35% | 2 | -34 USD |
| H4 kup i sprzedaj naraz | 26 | 8 / 18 | -1.801% | -6,04…+2,44% | -0.83 | 20% | 8 | -468 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 12 | 5 / 7 | -0.083% | -0,96…+0,80% | -0.18 | 43% | 5 | -10 USD |
| kupno | 6 | 0 / 6 | -2.326% | -2,43…-2,22% | -44.32 | <1% | 0 | -140 USD |
| opcja | 12 | 5 / 7 | -2.939% | -12,33…+6,45% | -0.61 | 27% | 5 | -353 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 30 | 10 / 20 | -1.674% | -5,38…+2,03% | -0.89 | 19% | 10 | -502 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 6 | 5 / 1 | +1.262% | +0,47…+2,06% | 3.11 | >99% | 5 | +76 USD |
| CFD · wzrost | 6 | 0 / 6 | -1.428% | -1,53…-1,32% | -27.15 | <1% | 0 | -86 USD |
| kupno · wzrost | 6 | 0 / 6 | -2.326% | -2,43…-2,22% | -44.32 | <1% | 0 | -140 USD |
| opcja · spadek | 6 | 5 / 1 | +11.293% | +2,67…+19,92% | 2.57 | >99% | 5 | +678 USD |
| opcja · wzrost | 6 | 0 / 6 | -17.172% | -18,71…-15,64% | -21.93 | <1% | 0 | -1030 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · krypto | 4 | 2 / 2 | -0.847% | -5,17…+3,48% | -0.38 | 35% | 2 | -34 USD |
| H4 kup i sprzedaj naraz · krypto | 26 | 8 / 18 | -1.801% | -6,04…+2,44% | -0.83 | 20% | 8 | -468 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 5 | 2 / 3 | -0.067% | -10,68…+10,55% | -0.01 | 50% | 2 | -3 USD |
| trend spadkowy | 25 | 8 / 17 | -1.995% | -6,00…+2,01% | -0.98 | 16% | 8 | -499 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H3 wybicie 20 świec · trend spadkowy | 4 | 2 / 2 | -0.847% | -5,17…+3,48% | -0.38 | 35% | 2 | -34 USD |
| H4 kup i sprzedaj naraz · panika | 5 | 2 / 3 | -0.067% | -10,68…+10,55% | -0.01 | 50% | 2 | -3 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 21 | 6 / 15 | -2.214% | -6,94…+2,51% | -0.92 | 18% | 6 | -465 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 2 | 0 / 2 | -3.706% | – | – | – | 0 | -74 USD |
| stop | 18 | 0 / 18 | -6.975% | -10,44…-3,51% | -3.94 | <1% | 0 | -1256 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H3 wybicie 20 świec | CFD | 1 | +0.000 pkt % | 0 | nie |
| H3 wybicie 20 świec | opcja | 1 | +0.000 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | CFD | 2 | +0.005 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -0.013 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | -0.348 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H3 wybicie 20 świec | CFD: **bez znaczenia**
- H3 wybicie 20 świec | opcja: **bez znaczenia**
- H4 kup i sprzedaj naraz | CFD: **bez znaczenia**
- H4 kup i sprzedaj naraz | kupno: **zaszkodził**
- H4 kup i sprzedaj naraz | opcja: **bez znaczenia**

### Pozycje długie (otwarte na starcie, zamykane 29.01.2027)
| instrument | typ | kierunek | otwarcie | teraz | wynik |
|---|---|---|---|---|---|
| BTC-USD | kupno | wzrost | 49860.25 | 49095.0898 | -1.73% (-17 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49095.0898 | -1.84% (-18 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49095.0898 | +1.23% (+12 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1566.72 | -1.52% (-15 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1566.72 | -1.63% (-16 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1566.72 | +1.01% (+10 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.0 | -2.32% (-23 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.0 | -2.43% (-24 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.0 | +1.81% (+18 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8046 | -1.86% (-19 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8046 | -1.97% (-20 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8046 | +1.35% (+14 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 463.89 | -0.96% (-10 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 463.89 | -1.07% (-11 USD) |
| BNB-USD | CFD | spadek | 467.44 | 463.89 | +0.45% (+5 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0492 | -2.19% (-22 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0492 | -2.30% (-23 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0492 | +1.68% (+17 USD) |
- Suma długich w USD: -143

To nie jest porada inwestycyjna.