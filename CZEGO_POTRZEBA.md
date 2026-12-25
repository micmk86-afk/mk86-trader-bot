# Czego potrzebuje bot i trader (wnioski z ok. 400 prób, 25.12.2026). To nie jest porada inwestycyjna.

## Co w wykresach naprawdę coś znaczyło (z danych, nie z teorii)
| sygnał z wykresu | wynik w testach |
|---|---|
| **zmienność** (rynek mocno się waha → mniej akcji) | jedyny pewny wynik: spadki ok. 1/3 mniejsze, zysk nieco niższy; potwierdzone na 7 z 7 nowych rynków (godzina/WYNIKI.md) |
| **trend długi** (cena nad średnią z 10–12 miesięcy) | chroni w powolnych bessach, w szybkich krachach mniej; zysku zwykle nie dodaje |
| trend dzienny (SMA20/50) | może coś dawać, niepewne – rozstrzygnie 29.01.2027 |
| przecięcia średnich, RSI, wybicia, świece 5 min i 1 h | po kosztach brak przewagi; przed kosztami tyle co losowanie |
| formacje (głowa z ramionami, flagi itd.), „68% trafień” | znikały na nowych danych |
| sezonowość (miesiące, święta, kursy walut) | słaba, niestała, mniejsza niż koszt |
**Jak czytać wykres, żeby nie tracić:** do decyzji „ile ryzyka” (zmienność, trend długi), a nie „kiedy kliknąć kup”.
Wykres mówi, jak bardzo się chronić, a nie przewiduje jutra.

## Czego potrzebuje trader
1. **Zasady zapisane przed transakcją** (wejście, wyjście, ile ryzyka) i trzymanie się ich – bez zmian po stracie.
2. **Ryzyko na transakcję najwyżej ok. 1% kapitału:** serie 13–18 strat z rzędu zdarzają się nawet przy dobrej regule.
3. **Mało transakcji:** koszty (spread, wymiana walut 0,5%) to największy wróg; każda transakcja musi je przebić.
4. **Dziennik:** co, dlaczego, po ile naprawdę kupione; dopiero ok. 400 transakcji mówi, czy reguła działa.
5. **Osobne pieniądze:** poduszka poza giełdą, IKE na plan długoterminowy, handel tylko z kwoty, którą można stracić.
6. **Bez dźwigni na start:** CFD i opcje w laboratorium traciły najszybciej (koszt finansowania, premia opcji).
7. **Stop-loss jako bezpiecznik, nie źródło zysku:** obcina katastrofy (−60%), ale zwykle obniża średni wynik.

## Czego potrzebuje bot
1. **Prawdziwych kosztów:** zapisu ceny z sygnału i ceny, po której naprawdę kupiono (/kupione @cena już to umie dla IKE);
   to samo dla handlu, jeśli kiedyś na prawdziwe pieniądze.
2. **Zamrożonych reguł:** zmiana reguły dopiero po wyniku na żywo (rejestr.json + reguła przed liczeniem – tak jak teraz).
3. **Wielkości pozycji ze zmienności:** sygnał na papierze powinien mówić też „ile”, nie tylko „kup”.
4. **Wyniku na żywo jako jedynej miary:** laboratorium, etf5m i krypto24 zbierają go od 26–28.12; ocena 29.01.2027.
5. **Prawdziwych danych zamiast przybliżeń:** stopy NBP i inflacja GUS są już w dane/ (sprawdzone: wynik IKE bez zmian).

## Jak sprawdzam (mój proces, poprawiony 25.12.2026)
1. Reguła w repo przed liczeniem; `python3 narzedzia/sprawdz_rejestr.py` pilnuje, czy tak było (75 z 85 wpisów potwierdzonych w git).
2. Korekta na wiele prób (Bonferroni) i sprawdzenie po fakcie każdego „zaliczonego”.
3. Jedna historia to jedna ścieżka: zapas bezpieczeństwa liczę na tysiącach losowo złożonych ścieżek (25% akcji: ok. 2–4% szans
   na spadek > 10% zależnie od przybliżenia obligacji; 30%: 6–12%).
4. **Przybliżenia sprawdzam pod kątem waluty**: test 2002–2026 dał fałszywy alarm, bo obligacje w dolarach (IEF) w zł straciły 39%
   przez kurs, a prawdziwe są w złotych. Zanim uwierzę wynikowi, sprawdzam, skąd się wziął.
5. Prawdziwe dane zamiast pamięci, gdy tylko się da (stopy NBP, inflacja GUS, KID funduszu: ETFBCASH 0,37% rocznie).
