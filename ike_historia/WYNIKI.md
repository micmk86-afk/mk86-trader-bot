# A1 + A2: podział IKE na historii od 2008 (poprawione 24.12.2026)

> **Poprawka 24.12.2026:** pierwsza wersja (23.12) liczyła na cenach miesięcznych, choć reguła mówiła o dziennych:
> Yahoo przy zapytaniu „cała historia” po cichu podaje miesiące. Spadki w środku miesiąca były niewidoczne, więc
> wyszły za małe (np. −7,6% zamiast −10,0%). Poniżej liczby na prawdziwych cenach dziennych (`wynik.txt`).

Dane dzienne z Yahoo, z dywidendami, portfel jak fundusz, przywracanie podziału co miesiąc (jak wpłaty).
Polskich obligacji (ETFBTBSP) nie ma w Yahoo przed 2022, więc wynik zależy od zastępstwa — to największa niepewność.

| Zastępstwo obligacji przed 2022 | Okres | 25/35/40: rocznie | najgorszy spadek | (przed poprawką) |
|---|---|---|---|---|
| a) obligacje euro (EUNH) w zł | 2009–2026 | +4,8% | −11,1% (06.2022) | −8,2% |
| b) obligacje euro bez waluty | 2009–2026 | +4,7% | −10,0% (06.2022) | −7,6% |
| c) obligacje USA (IEF) w zł, potem prawdziwy TBSP | 2008–2026 | +6,5% | −16,9% (08.2009) | −9,5% |
| d) obligacje USA w zł przez cały okres | 2008–2026 | +6,1% | −16,9% (08.2009) | −13,1% |
| e) bez pomocy złotego (wszystko w walutach) | 2008–2026 | +3,5% | −13,6% (03.2009) | −12,4% |

**A1 (czy spadek < 10% zawsze):** NIE. Na cenach dziennych podział 25/35/40 przekroczył 10% we wszystkich pięciu
scenariuszach (od −10,0% do −16,9%). Limit 10% przy obligacjach o zmiennej cenie nie jest osiągalny z 25% akcji.

**A2 (przywracanie podziału co miesiąc czy raz w roku):** różnica minimalna (±0,2 pkt rocznie, spadek ±0,2 pkt).
Wniosek: wystarczy kierować wpłaty tam, gdzie brakuje, jak robi asystent. Osobne roczne przestawianie niepotrzebne.

# A3: obligacje detaliczne EDO zamiast ETF-ów obligacji (oferta MF z grudnia 2026)
EDO1236: 1. rok 5,35%, potem inflacja + 2,00%; wcześniejszy wykup 3 zł na 100 zł, nie więcej niż narosłe odsetki,
więc wartość nigdy nie spada poniżej wpłaty. COI1230: 1. rok 4,75%, potem inflacja + 1,50%, wykup 2 zł.
W symulacji EDO rośnie równo o 5% rocznie (założenie: inflacja ok. 3% + marża); spadek liczy się tylko z akcji.

| Podział | w zł: najgorszy spadek | bez pomocy złotego | rocznie (przy założeniu EDO 5%) |
|---|---|---|---|
| **20 VWCE / 80 EDO** | **−6,3%** | **−11,4%** | +5,9% do +6,5% |
| 25 VWCE / 75 EDO | −8,0% | −15,0% | +6,1% do +6,8% |
| 30 VWCE / 70 EDO | −9,6% | −18,4% | +6,3% do +7,2% |
| 25/35/40 (obecny, z ETF-ami) | −10,0% do −16,9% | −13,6% | +3,5% do +6,5% |

(Liczby na cenach dziennych, poprawione 24.12.2026; wcześniej 20/80: −4,1% i −8,8%.)

**Wniosek:** EDO usuwa ryzyko spadku ceny obligacji (to ono dało −12,8% w 2022). Podział 20/80 z EDO ma najmniejsze spadki, ale po
poprawce w scenariuszu bez pomocy złotego też przekracza 10% (−11,4%). Ograniczenia: EDO nie kupisz w XTB — tylko na IKE-Obligacje
lub IKZE-Obligacje (PKO BP, Pekao) albo na zwykłym koncie obligacji; jedna osoba może mieć jedno IKE i jedno IKZE.
Wynik roczny EDO zależy od przyszłej inflacji, 5% to założenie.

# A4: IKE czy IKZE przy wypłacie po 5 latach (`ike_ikze.py`, 500 zł miesięcznie)
| Wynik roczny | IKE | IKZE (podatek 12%, wypłata też 12%) | IKZE, gdy wypłata wpadnie w 32% |
|---|---|---|---|
| 3% | 31 855 zł | 32 196 zł | 25 738 zł |
| 5% | 33 165 zł | 33 745 zł | 26 963 zł |
| 7% | 34 534 zł | 35 364 zł | 28 244 zł |

**Poprawka mojej wcześniejszej rady:** IKZE po 5 latach nie jest gorsze, jest nawet trochę lepsze, ale tylko gdy
zwrot podatku z PIT co roku też inwestujesz, a wypłata z IKZE nie przekroczy progu 120 tys. zł dochodu w roku
wypłaty. Jeśli przekroczy, IKZE wypada wyraźnie gorzej. Bezpieczne: wypłatę z IKZE robić w roku z niższym dochodem
albo trzymać IKZE dłużej (po 65. roku życia podatek tylko 10%). IKE jest prostsze i bez tego ryzyka.
