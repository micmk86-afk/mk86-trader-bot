# Laboratorium na papierze: stan na 2026-12-26 18:03 UTC

Tylko papier, bez prawdziwych pieniędzy. Każda transakcja = 1000 jednostek swojej waluty (USD, EUR albo PLN); od 26.12.2026 „kupno” w USD/EUR płaci przewalutowanie XTB 0,5% na stronę. Przedział 95% = gdzie z dużą szansą leży prawdziwa średnia.
Opcje wyceniane teoretycznie (Black-Scholes z historycznej zmienności), bo prawdziwe kursy opcji nie są dostępne bez logowania.
„Pewność zysku” = przybliżona szansa, że pomysł naprawdę zarabia po kosztach (z t). Przy wielu pomysłach kilka wygląda pewnie przypadkiem.

**Transakcji zamkniętych: 67, na zysk: 22, na stratę: 45; pozycji, które były na minusie i zamknęły się na plusie: 22.**

### Pomysły
| pomysł | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |
| H3 wybicie 20 świec | 14 | 6 / 8 | -1.294% | -3,17…+0,58% | -1.36 | 9% | 6 | -181 USD |
| H4 kup i sprzedaj naraz | 34 | 12 / 22 | -1.799% | -5,37…+1,77% | -0.99 | 16% | 12 | -612 USD |
| H5 powrót do średniej | 15 | 4 / 11 | -0.881% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Rodzaj instrumentu
| typ | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD | 28 | 12 / 16 | -0.115% | -0,55…+0,32% | -0.52 | 30% | 12 | -32 USD |
| kupno | 11 | 0 / 11 | -1.610% | -2,13…-1,09% | -6.08 | <1% | 0 | -177 USD |
| opcja | 28 | 10 / 18 | -3.760% | -8,40…+0,88% | -1.59 | 6% | 10 | -1053 USD |

### Kupno w USD/EUR bez przewalutowania (gdyby był rachunek walutowy w XTB; tylko transakcje od 26.12.2026)
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 11 | 3 / 8 | -0.610% | -1,13…-0,09% | -2.3 | 1% | 0 | -67 USD |

### Rynek
| rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| krypto | 67 | 22 / 45 | -1.884% | -3,85…+0,09% | -1.87 | 3% | 22 | -1262 USD |

### Kierunek
| typ · kierunek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| CFD · spadek | 17 | 10 / 7 | +0.274% | -0,28…+0,83% | 0.96 | 83% | 10 | +47 USD |
| CFD · wzrost | 11 | 2 / 9 | -0.717% | -1,23…-0,20% | -2.72 | <1% | 2 | -79 USD |
| kupno · wzrost | 11 | 0 / 11 | -1.610% | -2,13…-1,09% | -6.08 | <1% | 0 | -177 USD |
| opcja · spadek | 17 | 8 / 9 | +0.471% | -5,67…+6,62% | 0.15 | 56% | 8 | +80 USD |
| opcja · wzrost | 11 | 2 / 9 | -10.298% | -15,55…-5,04% | -3.84 | <1% | 2 | -1133 USD |

### Pomysł na każdym rynku (czy gdzie indziej pomógł)
| pomysł · rynek | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · krypto | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |
| H3 wybicie 20 świec · krypto | 14 | 6 / 8 | -1.294% | -3,17…+0,58% | -1.36 | 9% | 6 | -181 USD |
| H4 kup i sprzedaj naraz · krypto | 34 | 12 / 22 | -1.799% | -5,37…+1,77% | -0.99 | 16% | 12 | -612 USD |
| H5 powrót do średniej · krypto | 15 | 4 / 11 | -0.881% | -2,59…+0,83% | -1.01 | 16% | 4 | -132 USD |

### Stan rynku przy wejściu
| stan rynku | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| panika | 12 | 5 / 7 | -1.479% | -6,47…+3,51% | -0.58 | 28% | 5 | -178 USD |
| trend spadkowy | 55 | 17 / 38 | -1.972% | -4,13…+0,19% | -1.79 | 4% | 17 | -1085 USD |

### Pomysł w każdym stanie rynku
| pomysł · stan | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| H1 przecięcie średnich · trend spadkowy | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |
| H3 wybicie 20 świec · panika | 2 | 1 / 1 | -0.997% | – | – | – | 1 | -20 USD |
| H3 wybicie 20 świec · trend spadkowy | 12 | 5 / 7 | -1.344% | -3,52…+0,84% | -1.21 | 11% | 5 | -161 USD |
| H4 kup i sprzedaj naraz · panika | 7 | 2 / 5 | -2.638% | -11,31…+6,03% | -0.6 | 27% | 2 | -185 USD |
| H4 kup i sprzedaj naraz · trend spadkowy | 27 | 10 / 17 | -1.582% | -5,57…+2,40% | -0.78 | 22% | 10 | -427 USD |
| H5 powrót do średniej · panika | 3 | 2 / 1 | +0.904% | -0,73…+2,54% | 1.09 | 86% | 2 | +27 USD |
| H5 powrót do średniej · trend spadkowy | 12 | 2 / 10 | -1.328% | -3,37…+0,72% | -1.27 | 10% | 2 | -159 USD |

### Przyczyna straty (tylko straty)
| przyczyna | transakcji | zysk / strata | średnio | przedział 95% | t | pewność zysku | strata→zysk | suma |
|---|---|---|---|---|---|---|---|---|
| czas | 4 | 0 / 4 | -4.679% | -9,51…+0,15% | -1.9 | 3% | 0 | -187 USD |
| koszty | 15 | 0 / 15 | -1.918% | -3,16…-0,68% | -3.03 | <1% | 0 | -288 USD |
| stop | 22 | 0 / 22 | -7.249% | -10,37…-4,13% | -4.55 | <1% | 0 | -1595 USD |
| sygnał | 4 | 0 / 4 | -8.422% | -16,90…+0,05% | -1.95 | 3% | 0 | -337 USD |

### Pomysł a losowy bliźniak (ta sama transakcja, losowe wejście)
| pomysł · typ | par | różnica | t | bije losowanie |
|---|---|---|---|---|
| H1 przecięcie średnich | CFD | 1 | +0.254 pkt % | 0 | nie |
| H1 przecięcie średnich | opcja | 1 | +0.733 pkt % | 0 | nie |
| H3 wybicie 20 świec | CFD | 5 | +0.276 pkt % | 0.92 | nie |
| H3 wybicie 20 świec | opcja | 5 | +3.041 pkt % | 0.97 | nie |
| H4 kup i sprzedaj naraz | CFD | 2 | +0.559 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | kupno | 1 | -1.199 pkt % | 0 | nie |
| H4 kup i sprzedaj naraz | opcja | 2 | +8.909 pkt % | 0 | nie |
| H5 powrót do średniej | CFD | 3 | +0.631 pkt % | 0.98 | nie |
| H5 powrót do średniej | kupno | 3 | +0.631 pkt % | 0.97 | nie |
| H5 powrót do średniej | opcja | 3 | +6.301 pkt % | 1.09 | nie |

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
| BTC-USD | kupno | wzrost | 49860.25 | 49349.0586 | -1.23% (-12 USD) |
| BTC-USD | CFD | wzrost | 49860.25 | 49349.0586 | -1.34% (-13 USD) |
| BTC-USD | CFD | spadek | 49860.25 | 49349.0586 | +0.71% (+7 USD) |
| ETH-USD | kupno | wzrost | 1587.65 | 1577.14 | -0.86% (-9 USD) |
| ETH-USD | CFD | wzrost | 1587.65 | 1577.14 | -0.98% (-10 USD) |
| ETH-USD | CFD | spadek | 1587.65 | 1577.14 | +0.34% (+3 USD) |
| SOL-USD | kupno | wzrost | 61.3 | 60.04 | -2.26% (-23 USD) |
| SOL-USD | CFD | wzrost | 61.3 | 60.04 | -2.37% (-24 USD) |
| SOL-USD | CFD | spadek | 61.3 | 60.04 | +1.74% (+17 USD) |
| XRP-USD | kupno | wzrost | 0.8182 | 0.8027 | -2.09% (-21 USD) |
| XRP-USD | CFD | wzrost | 0.8182 | 0.8027 | -2.21% (-22 USD) |
| XRP-USD | CFD | spadek | 0.8182 | 0.8027 | +1.58% (+16 USD) |
| BNB-USD | kupno | wzrost | 467.44 | 466.03 | -0.50% (-5 USD) |
| BNB-USD | CFD | wzrost | 467.44 | 466.03 | -0.62% (-6 USD) |
| BNB-USD | CFD | spadek | 467.44 | 466.03 | -0.02% (-0 USD) |
| DOGE-USD | kupno | wzrost | 0.0503 | 0.0491 | -2.49% (-25 USD) |
| DOGE-USD | CFD | wzrost | 0.0503 | 0.0491 | -2.61% (-26 USD) |
| DOGE-USD | CFD | spadek | 0.0503 | 0.0491 | +1.97% (+20 USD) |
- Suma długich w USD: -132

To nie jest porada inwestycyjna.