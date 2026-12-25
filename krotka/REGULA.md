# Krótkoterminowe zarabianie na spadkach (krótka pozycja na S&P 500) – reguła zapisana 25.12.2026, przed liczeniem
Dane: SPY dziennie z dywidendami (krótka pozycja płaci dywidendę), 2000–2025. Decyzja na zamknięciu, wynik od następnej sesji.
Koszty jak CFD: 0,05% za każde otwarcie i zamknięcie + finansowanie 3% rocznie za dni w pozycji.
Trzy warianty (Bonferroni na 3: przedział 1−0,05/3):
1. **Trend:** krótko, gdy SPY < średnia 200 sesji; wyjście, gdy wróci powyżej.
2. **Po mocnym spadku w bessie:** SPY < średnia 200 i sesja ≤ −2% → krótko na 5 sesji.
3. **Po odbiciu w bessie:** SPY < średnia 200 i 3 sesje wzrostów z rzędu → krótko na 5 sesji.
Miara: zysk krótkiej pozycji po kosztach, liczony po latach. **Zaliczony**, gdy suma > 0 osobno w 2000–2012 i 2013–2025,
a dolna granica średniego rocznego wyniku (bootstrap po latach) > 0.
