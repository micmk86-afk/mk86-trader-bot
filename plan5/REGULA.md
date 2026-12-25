# 5 analiz ulepszeń planu (reguły zapisane 25.12.2026, przed liczeniem). IKE bez zmian: tylko liczenie, decyzja należy do właściciela.
Dane: dzienne zwroty w zł części planu z ike_historia/symulacja2.py (03.2008–11.2026), okna 5-letnie co miesiąc, 500 zł co miesiąc.
- **A. IKZE:** porównanie 1000 zł wpłaconych do IKZE (ulga PIT 12% albo 32%, zwrot dokładany do IKE w kolejnym roku, przy wypłacie
  ryczałt 10%) z 1000 zł w IKE (bez podatku) i na zwykłym koncie (19% od zysku); zwrot roczny 4,4% (mediana planu z historii) i 7%;
  horyzonty 5, 20 i 30 lat. Założenie: rozliczenie podatku w Polsce (niepotwierdzone). Limit IKZE 2027: 12 039,60 zł.
- **B. Część bezpieczna w złotych zamiast w euro:** XEON (gotówka w euro, w zł z wahaniem kursu) zastąpiona przez:
  B1 tę samą gotówkę euro bez ryzyka kursu (zwrot XEON w euro, kurs EUR/PLN z Yahoo); B2 gotówkę w zł według przybliżonych średnich rocznych
  stóp referencyjnych NBP minus 0,3% kosztu (wartości przybliżone, z pamięci, wpisane w kodzie). Opis: mediana, najgorszy wynik, okna > 10% spadku.
- **C. Wpłaty do części, której brakuje:** cała wpłata idzie tam, gdzie udział najbardziej poniżej celu; bez sprzedaży. Porównanie z
  wyrównywaniem co miesiąc i co rok.
- **D. Koszt przewalutowania:** 0,5% od kwoty zamienianej na euro (VWCE i XEON = 65% każdej wpłaty) przy kupnie i przy sprzedaży na końcu.
- **E. Co po 5 latach (30 lat, losowane kawałki historii po 3 miesiące, 1 000 ścieżek, 500 zł co miesiąc):** stałe 25% akcji (obecny plan),
  stałe 60%, ścieżka malejąca 80% → 20% akcji; reszta jak w planie (obligacje i gotówka 35:40). Opis: mediana, zły wynik 1 na 10,
  największy spadek typowej ścieżki.
