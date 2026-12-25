# Trzy obliczenia (reguły zapisane 25.12.2026 21:55 UTC, przed liczeniem). IKE bez zmian – tylko liczenie.
**A. Ile akcji zmieści się w limicie 10%?** Te same 172 okna 5-letnie (500 zł co miesiąc, prawdziwe stopy NBP − 0,3% dla gotówki w zł).
Akcje (VWCE) 20–60% co 5 pkt, reszta obligacje:gotówka 35:40. Wariant 1: stały udział. Wariant 2: udział akcji × min(1, 15% / zmienność
akcji z 63 dni), niewykorzystana część do gotówki w zł. Miara: okna ze spadkiem > 10% (cel: 0%), mediana, najgorszy, realnie.
Wynik: największy udział z 0% okien > 10%. Uwaga z góry: historia 2008–2026 to jedna ścieżka; zapas bezpieczeństwa trzeba odjąć.
**B. Zmienność na nowych rynkach (sprawdzenie T4 z plan6).** EFA, EEM, GLD, TLT, VNQ, EWJ, EWG (dane Yahoo, ceny skorygowane).
Cel zmienności = mediana zmienności danego rynku (żeby nie zmieniać średniego ryzyka), dźwignia maks. 1, gotówka 0%.
Zaliczony na rynku, gdy największy spadek mniejszy i Sharpe nie gorszy o więcej niż 0,05. Wynik ogólny: zaliczony na co najmniej 5 z 7.
**C. Prawdziwy koszt (spread) z wykresu:** estymator Corwina-Schultza z dziennych max/min dla instrumentów laboratorium (ostatni rok),
porównany z kosztem przyjętym w lab.py. Opis, bez werdyktu.
**D. Zapas bezpieczeństwa (zapisane przed liczeniem):** 5 000 ścieżek 5-letnich składanych z losowych kawałków historii 2008–2026
po 3 miesiące (prawdziwe stopy NBP dla gotówki w zł), 500 zł co miesiąc, wyrównanie co miesiąc. Dla 20/25/30/35% akcji: szansa
spadku > 10%, spadek „1 na 20” (5. percentyl), mediana. Pułap z zapasem = największy udział z szansą spadku > 10% poniżej 5%.
