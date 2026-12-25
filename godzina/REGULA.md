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
**F. Koszyk raz w miesiącu: trend 12 m + zmienność (zapisane przed liczeniem, 1 test).** ETF-y: SPY EFA EEM TLT IEF GLD VNQ DBC
(Yahoo, ceny skorygowane, od wspólnego startu). Koniec miesiąca: biorę tylko te z dodatnim zwrotem z 12 miesięcy, wagi odwrotnie do
zmienności z 63 dni, cały koszyk skalowany do 10% zmienności rocznej (suma wag maks. 1, reszta gotówka 0%), koszt 0,1% od obrotu.
Porównanie: 60/40 (SPY/IEF) i równe wagi wszystkich 8, oba wyrównywane co miesiąc z tym samym kosztem.
Zaliczony, gdy w obu połowach okresu (podział w połowie) zysk roczny ≥ 60/40 i największy spadek mniejszy niż 60/40.
**G. Dłuższa historia 2002–2026 (zapisane przed liczeniem).** Akcje: SPY (USA jako przybliżenie świata, ceny skorygowane) w zł po kursie
USD/PLN NBP; obligacje: IEF w zł (to samo przybliżenie co w ike_historia/symulacja2.py); gotówka w zł: stopa NBP − 0,3%.
Okna 5-letnie co miesiąc, 500 zł, wyrównanie co miesiąc, 20/25/30% akcji. Miara: okna ze spadkiem > 10%, największy spadek, mediana.
Uwaga z góry: SPY to nie świat, a IEF w zł to nie polskie obligacje – to test warunków skrajnych, nie dokładna symulacja.
**H. Akcje z zabezpieczeniem walutowym (zapisane przed liczeniem, opis).** Plan 25/35/40 z ETFBCASH (prawdziwe stopy NBP), 172 okna.
Część akcyjna: (1) VWCE jak dotąd (akcje świata w zł, z kursem); (2) akcje świata „zabezpieczone”: zwrot ACWI w USD + różnica stóp
(stopa NBP − stopa 3M USA z ^IRX) / 252, bez kursu. Miara: okna > 10%, największy spadek, mediana. Bez werdyktu – informacja.
**J. Polskie obligacje zamiast IEF (zapisane przed liczeniem).** Miesięczna rentowność polskich obligacji 10-letnich (Trading Economics
przez Firecrawl Alexandria). Zwrot miesięczny ≈ y/12 − 5 × Δy (czas trwania ok. 5 jak ETFBTBSP), rozłożony równo na dni miesiąca.
Te same 172 okna, plan 25/35/40 z ETFBCASH (prawdziwe stopy NBP). Miara: okna > 10%, największy spadek, mediana; porównanie z IEF.
**L. Podział części bezpiecznej (zapisane przed liczeniem).** Akcje 25% stałe; ETFBTBSP 15/25/35/45/55/65% (reszta ETFBCASH).
Polskie obligacje z rentowności (J), ETFBCASH na stopie NBP, 5 000 ścieżek jak w D + 172 okna historii, wpłaty jak bot (K).
Wybór: największa mediana przy szansie spadku > 10% poniżej 5% i 0% okien historii ponad 10%. Opis; decyzja właściciela.
