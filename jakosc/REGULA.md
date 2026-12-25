# Ocena fundamentów (czynnik jakości): czy najlepiej ocenione spółki biją rynek? (reguła zapisana 25.12.2026, przed liczeniem)

**Dane:** oficjalne raporty roczne spółek z USA w SEC (XBRL „frames”), lata obrotowe 2010–2024; ceny z bazy swieta_skan
(ok. 1 300 spółek) i Yahoo. Ticker z dzisiejszej listy SEC (spółki, które upadły lub zniknęły, odpadają: wynik będzie zawyżony).
**Ocena w 5 kategoriach** (każda jako percentyl wśród spółek z danymi w danym roku):
1. rentowność: zysk netto / aktywa (więcej = lepiej),
2. płynność: aktywa obrotowe / zobowiązania krótkoterminowe (więcej = lepiej),
3. zadłużenie: zobowiązania / aktywa (mniej = lepiej),
4. przepływy gotówki: gotówka z działalności operacyjnej / aktywa (więcej = lepiej),
5. wycena: zysk netto / wartość rynkowa (więcej = taniej = lepiej; tylko gdy znana liczba akcji).
Wynik spółki = średnia dostępnych kategorii (minimum 4 z 5).
**Portfel:** 1 maja roku R+1 (raporty za rok R są już publiczne) kup po równo 20% najlepiej ocenionych spółek, trzymaj 12 miesięcy.
Porównanie z równym koszykiem wszystkich ocenionych spółek i z najgorszymi 20%. Koszt 0,5% rocznie (wymiana portfela).
Lata formowania: 2011–2025 (ostatni rok niepełny, do dziś).
**Zaliczony,** gdy najlepsze 20% biją równy koszyk osobno w 2011–2017 i 2018–2025, a dolna granica 95% przedziału
(bootstrap po latach) średniej rocznej nadwyżki w całym okresie > 0. Jedna próba.
