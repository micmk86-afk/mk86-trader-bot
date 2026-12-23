# Sklepy w Polsce a giełda: reguły testu (zapisane 24.12.2026, przed policzeniem wyników)

Pytanie: czy sezonowość zakupów w sklepach spożywczych, odzieżowych i z elektroniką daje wzór kupna,
sprzedaży lub stopu na akcjach spółek handlowych?

## Dane
- Sprzedaż: Eurostat `sts_trtu_m`, Polska, wolumen sprzedaży detalicznej, indeks 2021 = 100, **bez wyrównania
  sezonowego** (żeby widać było miesiące), według działów PKD: ogółem (G47), żywność (G47_FOOD / G4711),
  odzież (G4771), obuwie (G4772), elektronika i AGD (G474, G4754). Dane z konkretnych produktów i sklepów
  (Nielsen, GfK) są płatne i niedostępne.
- Kursy: Yahoo, miesięczne zamknięcia z dywidendami.
  - spożywcze: Dino (DNP.WA), Jerónimo Martins = Biedronka (JMT.LS), Eurocash (EUR.WA), Żabka (ZAB.WA)
  - odzież: LPP (LPP.WA), Pepco (PCO.WA), VRG (VRG.WA); dla porównania Inditex (ITX.MC), H&M (HM-B.ST)
  - elektronika: Action (ACT.WA), AB (ABE.WA), Ceconomy = MediaMarkt (CEC.DE), Allegro (ALE.WA)
  - pominięte: CCC (brak w Yahoo), Modivo (niejasna historia tickera), Lidl, Kaufland, RTV Euro AGD,
    Media Expert, x-kom (nie są na giełdzie).
- Odniesienie: spółki z GPW względem MSCI Poland (EWP przeliczony na złote), zagraniczne względem Euro Stoxx 50.

## T1. Sezonowość akcji (miesiąc roku)
Nadwyżka miesięczna = zwrot spółki − zwrot odniesienia. Koszyk branży = średnia spółek z danego miesiąca.
Lata dzielimy na połowę uczącą (do 2013) i testową (od 2014). W połowie uczącej wybieramy 3 najlepsze i 3
najgorsze miesiące koszyka. **Zaliczone**, gdy w połowie testowej różnica (3 najlepsze − 3 najgorsze) jest
dodatnia, a 95% przedział z losowania całych lat nie obejmuje zera. Dodatkowo podajemy korelację rang profilu
miesięcy między połowami (stabilność).

## T2. Sygnał ze sprzedaży
Wzrost sprzedaży rok do roku w branży, z opóźnieniem 2 miesięcy (tyle trwa publikacja). Trzymamy koszyk branży
w miesiącu t, gdy wzrost z miesiąca t−2 jest powyżej mediany z poprzednich 36 miesięcy; w przeciwnym razie
odniesienie. **Zaliczone**, gdy średnia nadwyżka nad stałym trzymaniem koszyka jest dodatnia, a 95% przedział
z losowania lat nie obejmuje zera.

## T3. Stop
Miesięczne zamknięcia koszyka. Wyjście do gotówki, gdy koszyk spadnie o 15% od szczytu; powrót, gdy zamknięcie
wróci nad średnią z 10 miesięcy. **Zaliczone**, gdy największy spadek kapitału jest mniejszy o co najmniej
jedną trzecią, a roczny zwrot niższy najwyżej o 1 punkt procentowy niż przy stałym trzymaniu.

## T4. Opis (bez handlu)
Profil sprzedaży według miesięcy dla każdej branży i średni wzrost rok do roku w latach.

Wynik testu nie zmienia reguł bota ORB ani planu IKE; zaliczony test byłby tylko kandydatem do obserwacji.

## Uzupełnienie (24.12.2026, po pobraniu danych, przed liczeniem wyników)
Eurostat nie podaje dla Polski odzieży (G4771), a elektronika (G474) jest dopiero od 2021 r., za krótko na T2
(potrzeba 12 + 36 miesięcy historii). Dlatego w T2 dla odzieży i elektroniki używamy najbliższej długiej serii:
sprzedaż artykułów nie-spożywczych bez paliw (G47_NFOOD_X_G473, od 2000 r.). W T4 (opis) elektronika pokazana jest
z G474 od 2021 r. Spożywcze bez zmian: G47_FOOD (od 2000 r.).
