# Laboratorium na papierze: stan na 2026-12-26 16:10 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 65, na zysk: 22, na stratę: 43; pozycji, które były na minusie i zamknęły się na plusie: 22.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec | 14 | 6 / 8 | -1.308% | -3,20…+0,58% | -1.36 | 9% | 6 | -183 USD |
| H4 kup i sprzedaj naraz | 34 | 12 / 22 | -1.809% | -5,38…+1,77% | -0.99 | 16% | 12 | -615 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.886% | -2,59…+0,82% | -1.02 | 15% | 4 | -133 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 27 | 12 / 15 | -0.075% | -0,51…+0,36% | -0.34 | 37% | 12 | -20 USD |
| kupno | 11 | 0 / 11 | -1.611% | -2,13…-1,09% | -6.08 | <1% | 0 | -177 USD |
| opcja | 27 | 10 / 17 | -3.261% | -7,96…+1,44% | -1.36 | 9% | 10 | -881 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 11 | 3 / 8 | -0.611% | -1,13…-0,09% | -2.31 | 1% | 0 | -67 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 65 | 22 / 43 | -1.658% | -3,63…+0,32% | -1.65 | 5% | 22 | -1078 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 16 | 10 / 6 | +0.366% | -0,20…+0,93% | 1.27 | 90% | 10 | +59 USD |
| CFD · wzrost | 11 | 2 / 9 | -0.717% | -1,23…-0,20% | -2.72 | <1% | 2 | -79 USD |
| kupno · wzrost | 11 | 0 / 11 | -1.611% | -2,13…-1,09% | -6.08 | <1% | 0 | -177 USD |
| opcja · spadek | 16 | 8 / 8 | +1.595% | -4,50…+7,69% | 0.51 | 69% | 8 | +255 USD |
| opcja · wzrost | 11 | 2 / 9 | -10.325% | -15,59…-5,06% | -3.84 | <1% | 2 | -1136 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · krypto | 14 | 6 / 8 | -1.308% | -3,20…+0,58% | -1.36 | 9% | 6 | -183 USD |
| H4 kup i sprzedaj naraz · krypto | 34 | 12 / 22 | -1.809% | -5,38…+1,77% | -0.99 | 16% | 12 | -615 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.886% | -2,59…+0,82% | -1.02 | 15% | 4 | -133 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 12 | 5 / 7 | -1.487% | -6,45…+3,47% | -0.59 | 28% | 5 | -178 USD |
| trend spadkowy | 53 | 17 / 36 | -1.697% | -3,87…+0,47% | -1.53 | 6% | 17 | -900 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · trend spadkowy | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.982% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 12 | 5 / 7 | -1.363% | -3,56…+0,84% | -1.21 | 11% | 5 | -164 USD |
| H4 kup i sprzedaj naraz · panika | 7 | 2 / 5 | -2.646% | -11,26…+5,97% | -0.6 | 27% | 2 | -185 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 27 | 10 / 17 | -1.592% | -5,59…+2,40% | -0.78 | 22% | 10 | -430 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.882% | -0,72…+2,48% | 1.08 | 86% | 2 | +26 USD |
| H5 powrót do średniej · trend spadkowy | 12 | 2 / 10 | -1.328% | -3,37…+0,72% | -1.27 | 10% | 2 | -159 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 4 | 0 / 4 | -4.679% | -9,51…+0,15% | -1.9 | 3% | 0 | -187 USD |
| koszty | 15 | 0 / 15 | -1.945% | -3,19…-0,69% | -3.05 | <1% | 0 | -292 USD |
| stop | 22 | 0 / 22 | -7.253% | -10,38…-4,12% | -4.54 | <1% | 0 | -1596 USD |
| sygnał | 2 | 0 / 2 | -7.340% | – | – | – | 0 | -147 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 1 | +0.244 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 1 | +0.635 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 4 | +0.432 pkt % | 1.29 | nie |
| H3 wybicie 20 świec | opcja | 4 | +4.686 pkt % | 1.34 | nie |
| H4 kup i sprzedaj naraz | CFD | 2 | +0.563 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -1.208 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | +8.964 pkt % | 0 | nie |
| H5 powrót do średniej | CFD | 1 | +1.913 pkt % | 0 | nie |
| H5 powrót do średniej | kupno | 1 | +1.922 pkt % | 0 | nie |
| H5 powrót do średniej | opcja | 1 | +17.681 pkt % | 0 | nie |

### Werdykt: pomógł / zaszkodził / bez znaczenia (średnio po kosztach, t > 2 lub t < −2); przydatny tylko, gdy też bije losowanie
- H1 przecięcie średnich | CFD: **bez znaczenia**
- H1 przecięcie średnich | opcja: **bez znaczenia**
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
| BTC-USD | kupno | wzrost | 49864.1797 | 49335.8906 | -1.26% (-13 USD) |
| BTC-USD | CFD | wzrost | 49864.1797 | 49335.8906 | -1.38% (-14 USD) |
| BTC-USD | CFD | spadek | 49864.1797 | 49335.8906 | +0.74% (+7 USD) |
| ETH-USD | kupno | wzrost | 1587.8199 | 1573.9399 | -1.07% (-11 USD) |
| ETH-USD | CFD | wzrost | 1587.8199 | 1573.9399 | -1.19% (-12 USD) |
| ETH-USD | CFD | spadek | 1587.8199 | 1573.9399 | +0.56% (+6 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 59.98 | -2.35% (-24 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 59.98 | -2.47% (-25 USD) |
| SOL-USD | CFD | spadek | 61.3 | 59.98 | +1.84% (+18 USD) |
| XRP-USD | kupno | wzrost | 0.8183 | 0.805 | -1.83% (-18 USD) |
| XRP-USD | CFD | wzrost | 0.8183 | 0.805 | -1.94% (-19 USD) |
| XRP-USD | CFD | spadek | 0.8183 | 0.805 | +1.31% (+13 USD) |
| BNB-USD | kupno | wzrost | 467.17 | 465.95 | -0.46% (-5 USD) |
| BNB-USD | CFD | wzrost | 467.17 | 465.95 | -0.58% (-6 USD) |
| BNB-USD | CFD | spadek | 467.17 | 465.95 | -0.05% (-1 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0493 | -2.07% (-21 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0493 | -2.19% (-22 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0493 | +1.56% (+16 USD) |
- Suma długich w USD: -128

To nie jest porada inwestycyjna.