# Każdy ETF: kiedy kupić, ile trzymać, kiedy sprzedać (reguła zapisana 25.12.2026, przed liczeniem)

**Lista (ok. 115):** 10 funduszy z listy właściciela (VWCE, IUSQ, IWDA, EIMI, SXR8, VOO, EQQQ, EXSA, ETFBW20TR, SGLN),
60 ETF-ów sektorowych/surowcowych/obligacyjnych z swieta_skan, 45 krajowych z kraje, plus SPY, ACWI, ETFBTBSP, XEON.
Dane miesięczne z Yahoo z dywidendami. Dla krótkiej historii UCITS: wynik tylko opisowy.

**1. Kiedy kupić (test):** dla każdego ETF z ≥ 20 latami najlepszy miesiąc kupna (zwrot w tym miesiącu) wybrany na
2000–2012; czy w 2013–2025 ten miesiąc był lepszy niż średni miesiąc tego ETF? Zaliczony, gdy średnia przewaga po
koszcie 1% > 0 i dolna granica 95% przedziału (bootstrap po ETF-ach) > 0.
**2. Ile trzymać (opis):** odsetek okresów z zyskiem przy trzymaniu 1, 12, 36, 60, 120 miesięcy, najgorszy wynik.
**3. Kiedy sprzedać (test):** reguła „sprzedaj po +20% od zakupu, odkup po miesiącu” oraz „sprzedaj po −10% od szczytu,
odkup po powrocie powyżej średniej z 10 miesięcy”, wobec trzymania, dla ETF-ów z ≥ 15 latami, koszt 1% za każdą zmianę.
Zaliczona, gdy bije trzymanie w ≥ 60% ETF-ów i mediana przewagi > 0 osobno w 2000–2012 i 2013–2025.
Trzy próby (Bonferroni na 3).
