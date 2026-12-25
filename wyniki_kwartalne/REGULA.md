# Kupuj po dobrych wynikach kwartalnych (reguła zapisana 25.12.2026, przed liczeniem)
Dane: SEC XBRL frames, zysk na akcję rozwodniony (EarningsPerShareDiluted, USD/akcję) za kwartały Q1–Q3 2010–2025
(Q4 nie ma w ramkach kwartalnych). Ceny: swieta_skan/cache.json.gz (spółki USA, do końca 2025; brak spółek zniknętych).
**Niespodzianka** = (EPS kwartału − EPS tego samego kwartału rok wcześniej) / cena w dniu decyzji.
**Dzień decyzji** = koniec kwartału + 50 dni (do tego czasu duże spółki muszą złożyć raport 10-Q).
Kupno 10% spółek z największą niespodzianką, trzymanie 63 sesje. Miara: średni zwrot tej grupy minus średni zwrot
wszystkich spółek z danymi, po koszcie 0,5%. Jedna próba.
**Zaliczony**, gdy średnia z kwartałów > 0, dolna granica 95% (bootstrap po kwartałach) > 0, dodatnio w ≥ 60%
kwartałów oraz średnia > 0 osobno w 2010–2017 i 2018–2025. Opisowo: najgorsze 10% i różnica najlepsze − najgorsze.
