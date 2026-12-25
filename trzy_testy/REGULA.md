# Trzy testy: przełom miesiąca, dokupowanie w spadkach, rebalansowanie progowe (reguła zapisana 25.12.2026, przed liczeniem)
Trzy próby, korekta Bonferroniego na 3 (przedziały 98,3%).

## 1. Przełom miesiąca (S&P 500 ^GSPC i ACWI, dzienne od 2000 / od debiutu)
Dni „przełomu”: ostatnia sesja miesiąca i 3 pierwsze sesje następnego. Miara: średni dzienny zwrot w dniach przełomu
minus średni zwrot w pozostałe dni. **Zaliczony**, gdy różnica > 0 osobno w 2000–2012 i 2013–2025, a w 2013–2025 dolna
granica przedziału (bootstrap blokami miesięcznymi) > 0 dla ^GSPC, ORAZ strategia „CFD tylko w dniach przełomu, poza nimi
gotówka” po kosztach (spread 0,1% za wejście+wyjście, finansowanie 8,8%/rok za dni w rynku) daje w 2013–2025 więcej
niż gotówka i więcej na dzień w rynku niż zwykłe trzymanie.

## 2. Dokupowanie w spadkach (plan IKE, dane plan_test/zmiennosc: akcje świata, obligacje, euro-gotówka w zł)
Wariant B: część akcyjna wpłaty (25%) trafia do euro-gotówki; gdy akcje świata są ≥ 15% pod szczytem, cała odłożona
na ten cel gotówka idzie w akcje (koszt FX 0,5%). Reszta jak w planie. Porównanie z planem (A) we wszystkich 5-letnich
oknach startujących co miesiąc 2008–2021 oraz w całym okresie. **Zaliczony**, gdy B ma większą końcową wartość
w ≥ 60% okien i w całym okresie, a największy spadek nie jest gorszy o więcej niż 1 pkt.

## 3. Rebalansowanie progowe (ten sam plan IKE)
Wariant C: gdy któraś część odjedzie od 25/35/40 o ≥ 5 pkt proc., sprzedaj nadwyżkę i wyrównaj (koszt FX 0,5% od
przesuniętej kwoty po stronie funduszy w euro). Porównanie z planem (A, wpłaty dokupują brakujące) i z rebalansem raz
w roku. **Zaliczony**, gdy C ma większą wartość niż A w ≥ 60% okien 5-letnich i w całym okresie, a największy spadek
nie jest gorszy niż w A o więcej niż 1 pkt.
