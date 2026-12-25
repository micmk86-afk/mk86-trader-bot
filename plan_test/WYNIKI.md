# Test całego planu IKE na historii 2008–2026 (25.12.2026)

Plan dokładnie tak, jak działa w bocie: 500 zł co miesiąc w dniu wpłaty, podział 25/35/40,
wpłata dokupuje to, czego brakuje (`ike.plan_zakupu`), bez sprzedawania. Koszty: przewalutowanie
XTB 0,5% na funduszach w euro, prowizja 0 zł. Zamienniki przed debiutem ETF-ów: ACWI, IEF (potem
prawdziwy ETFBTBSP), XEON, wszystko przeliczone na złote. Kod: `test.py`, strona: `raport.html`,
w bocie: `/test`. Test odświeża się sam w pierwszy piątek miesiąca.

| Sposób (226 wpłat, 113 000 zł) | Na koncie | Zysk | Największy spadek |
|---|---|---|---|
| **Twój plan** | **199 181 zł** | **+86 181 zł** | −16,8% |
| Plan + sprzedaż i wyrównanie w styczniu | 195 701 zł | +82 701 zł | −16,8% |
| Plan z paniką (sprzedaj przy −20% na giełdzie, wróć po odbiciu) | 187 975 zł | +74 975 zł | −18,0% |
| Same akcje świata | 421 782 zł | +308 782 zł | −33,0% |
| Sama euro-gotówka | 127 178 zł | +14 178 zł | −21,9% |

**Każdy możliwy 5-letni okres** (start w każdym miesiącu): plan średnio +14,0%, najgorzej +4,7%,
żaden okres na minusie. Same akcje: średnio +34,9%, najgorzej +7,0%. Euro-gotówka: na minusie
w 32% okresów.

**Rok po roku:** plan na plusie w 15 z 18 lat. Najgorsze lata: 2017 (−6,0%), 2022 (−5,9%) i 2012 (−3,9%).
Najlepszy: 2011 (+19,0%). Po inflacji: 199 181 zł wobec wpłat wartych dziś 166 812 zł, czyli realnie
+32 369 zł.

## Wnioski
1. **Plan działa:** w żadnym 5-letnim okresie od 2008 r. nie stracił pieniędzy.
2. **Wyrównanie przez wpłaty jest lepsze niż sprzedawanie raz w roku:** +3 480 zł, bo mniej przewalutowań.
3. **Panika kosztuje:** sprzedaż przy −20% i powrót po odbiciu to −11 206 zł. Plan na kryzys (`/kryzys`) chroni przed tym.
4. **Uczciwie: limit spadku 10% bywa przekraczany.** Chwilowy spadek powyżej 10% zdarzył się w 79% pięcioletnich
   okresów, a największy wyniósł −16,8%. Główny powód to kurs euro (40% w euro-gotówce): w latach 2012 i 2017
   złoty mocno zyskiwał. To nie jest strata pieniędzy na koniec, tylko chwilowy spadek wartości w złotych.
5. **Same akcje dałyby ponad 2 razy więcej**, ale ze spadkiem −33% (w 2008 r. i dłużej). Podział planu
   kupuje spokój kosztem zysku. Zmiana podziału to decyzja właściciela, nie bota.
