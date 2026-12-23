# Test: dzień decyzji Fed (pomysł 5; reguła zapisana 24.12.2026, przed liczeniem)

**Skąd pomysł:** Lucca i Moench, „The Pre-FOMC Announcement Drift” (Journal of Finance, 2015): w latach 1994–2011
S&P 500 rósł średnio o ok. 0,5% w 24 godzinach przed ogłoszeniem decyzji Fed. Kurov, Wolfe i Gilbert (Finance
Research Letters, 2021) piszą, że po 2015 efekt prawie zniknął. Sprawdzamy sami.

**Daty:** zaplanowane posiedzenia Fed (bez nadzwyczajnych i głosowań pisemnych), dzień ogłoszenia decyzji.
1994–2018: plik FOMC_dates.csv (repozytorium tobiasi/FOMCscrape, kolumna Scheduled = 1), 2019–2026: oficjalne
strony federalreserve.gov (fomchistorical2019/2020, fomccalendars). Lista w fed/daty.csv.

**Dane:** SPY, ceny dzienne skorygowane o dywidendy, od 1994 (Yahoo, period1/period2; sprawdzone strażnikiem).

**F1 (główny):** zakup SPY na zamknięciu dnia przed decyzją, sprzedaż na zamknięciu dnia decyzji. Wynik minus
średni zwykły dzień (wszystkie pozostałe dni) minus koszt 0,05% za całą transakcję (spread i poślizg ETF w XTB).
**Oceniamy na latach 2016–2026** (po publikacji badania; to te warunki, w których działalibyśmy teraz).
Zaliczony: średnia po kosztach > 0 i 95% przedział (losowanie dni decyzji) cały powyżej zera.

**F2 (opisowy, do ryzyka):** czy w dni decyzji ruchy są większe niż zwykle (średni ruch bezwzględny).
Nie jest sygnałem; jeśli tak, bot może ostrzegać w te dni.

Lata 1994–2015 liczymy tylko dla porównania z badaniem, nie do oceny.
