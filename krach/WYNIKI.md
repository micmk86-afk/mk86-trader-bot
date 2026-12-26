# Krach giełdowy (26.12.2026, reguły: REGULA.md). To nie jest porada inwestycyjna.
**K1. Ile czekać po spadku** (od dnia, gdy spadek pierwszy raz przekroczył próg):
| rynek, spadek | bess | dalej do dna (średnio) | do połowy odrobienia (mediana / najdłużej) | do szczytu (mediana / najdłużej) |
|---|---|---|---|---|
| SPY −20% | 4 | do −40% | 239 / 702 sesji (ok. 1 / 2,8 roku) | 706 / 1 415 sesji (ok. 2,8 / 5,6 roku) |
| SPY −30% | 3 | do −46% | 258 / 575 sesji | 974 / 1 288 sesji |
| WIG −20% | 5 | do −50% | 27 / 34 miesiące | 40 / 160 miesięcy (raz 13 lat) |
| akcje świata w zł (ACWI) −20% | 2 | do −32% | 65 / 108 sesji (ok. 3 / 5 miesięcy) | 198 / 254 sesje (ok. 10 / 12 miesięcy) |
Spadek o 20% zwykle nie jest dnem – średnio rynek spadał dalej o połowę tej drogi. Akcje świata w złotych wracały najszybciej (złoty słabnie w panice).
**K2. Kupno po spadku o 20/30/40% – ❌ brak stałej przewagi.** SPY: od −4 do +13 pkt wobec kupna w dowolnym dniu; WIG: od −60 do +212 pkt.
Bess jest za mało (2–5), wyniki skaczą. Wniosek: nie da się wiarygodnie „trafić w dno”; regularne wpłaty i tak kupują taniej w spadkach.
**K3. Zarabianie na spadku (CFD na spadek, cena pod SMA200 i −10% od szczytu, wyjście nad SMA200, finansowanie 5% rocznie) – ❌.**
SPY: 20 transakcji, 3 na plus, suma −77%; WIG: 18 transakcji, 3 na plus, suma −147%. Najlepsze +21% / +38%, ale szybkie odbicia zjadają resztę.
**K4. Czekanie na zysk po zakupie (szansa, że wynik jest na plus po N):**
| po | 1 dniu | tygodniu | miesiącu | 3 mies. | pół roku | roku | 2 latach | 5 latach |
|---|---|---|---|---|---|---|---|---|
| SPY | 54% | 59% | 66% | 72% | 76% | 82% | 84% | 85% |
| akcje świata w zł | 54% | 58% | 65% | 74% | 81% | 91% | 99,8% | 100% |
| WIG (miesięcznie) | – | – | 57% | 61% | 66% | 67% | 68% | 81% |
**Wniosek dla bota:** po otwarciu pozycji czekamy – w krótkim terminie to prawie rzut monetą; szansa na zysk rośnie z czasem.

## K5 i K6 (dopisek, reguła zapisana przed liczeniem)
**K5. Kupno przy panice (VIX > 30), trzymanie rok:** formalnie ✅ (35 kupień, średnio +13,4% wobec +12,1% w dowolnym dniu, 74% na plus).
**Kontrola po fakcie – przewagi właściwie nie ma:** zakup w dowolnym dniu był na plus po roku w 82% przypadków, czyli **częściej** niż zakup w panice (74%).
Średnią podnoszą 2–3 odbicia (2009, 2020); najgorszy zakup −40% (wrzesień 2008). Próg 70% w regule był za łagodny – zapisuję to jako lekcję.
**K6. Ucieczka do gotówki pod SMA200:** 1994–2010 ✅ (spadek −29% zamiast −55%, zysk 7,0% zamiast 7,5% rocznie);
2010–2026 ❌ (zysk 9,7% zamiast 14,0% rocznie – fałszywe alarmy kosztowały 4,3 pkt rocznie). Działa w długich bessach, przegrywa w szybkich odbiciach.
**Razem dla bota:** nie ma wiarygodnego sygnału „teraz krach – sprzedaj / teraz dno – kup”. W planie IKE ochronę przed krachem daje podział
25% akcji / 75% obligacje i gotówka, a nie zgadywanie momentu. Bot przy krachu mówi: czekaj, nie sprzedawaj w panice, wpłacaj dalej.

## K7. Czy odwrócona krzywa rentowności zapowiada krach? (dopisek 2) – ❌ wg reguły, wskazówka słaba
Odwrócenia (10-latki USA tańsze niż bony 3-miesięczne): 08.2000, 08.2006, 06.2019, 03.2020, 11.2022. W 4 z 5 w ciągu 2 lat przyszedł spadek SPY ≥ 20% (80%).
Według reguły szansa bazowa = 51% → przewaga 1,6×, poniżej progu 2× → ❌. **Uczciwa poprawka po fakcie:** baza z reguły liczyła też dni, gdy rynek już był
w bessie; przy liczeniu tylko nowych spadków baza = 31% (przewaga 2,6×). Ale: 2019 i 2020 to ten sam krach (COVID, którego krzywa nie „przewidziała”),
a odwrócenie z 2022 nie dało krachu. Realnie 3 trafienia na 4 sygnały i bez daty – krach przychodził po 6–20 miesiącach.
**Wniosek:** to ostrzeżenie „ryzyko większe niż zwykle”, nie sygnał do sprzedaży. Bot go nie używa do handlu; w IKE ochrona = podział 25/75.
