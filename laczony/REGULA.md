# Łączony test: kupuj ETF tylko, gdy zgadzają się co najmniej 2 sygnały (reguła zapisana 25.12.2026, przed liczeniem)

ETF-y: te same co w etf_wszystkie (ok. 100), tylko te z danymi od 2000 r. i pełnymi latami 2013–2025.
Sygnały dla każdego miesiąca kalendarzowego, ustalone WYŁĄCZNIE na danych 2000–2012:
1. **Miesiąc:** miesiąc jest wśród 3 najlepszych miesięcy tego ETF w latach 2000–2012.
2. **Święta:** listopad lub grudzień (okno przed Bożym Narodzeniem).
3. **Pora roku:** listopad–kwiecień („sprzedaj w maju”).
Strategia w latach 2013–2025: w danym miesiącu trzymaj ETF, gdy zgadzają się ≥ 2 sygnały; inaczej gotówka 0,15% na miesiąc.
Koszt 0,5% za każde wejście i każde wyjście (1% za pełny ruch). Porównanie z trzymaniem tego samego ETF przez cały czas.
**Zaliczony,** gdy strategia bije trzymanie w ≥ 60% ETF-ów, mediana przewagi > 0 i dolna granica 95% przedziału
(bootstrap po ETF-ach) średniej przewagi rocznej > 0. Jedna próba.
Opisowo także: wynik przy zgodzie wszystkich 3 sygnałów i przy co najmniej 1 sygnale.
