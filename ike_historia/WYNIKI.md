# A1 + A2: podział IKE na historii od 2008 (policzone 23.12.2026)

Dane dzienne z Yahoo, z dywidendami, portfel jak fundusz, przywracanie podziału co miesiąc (jak wpłaty).
Polskich obligacji (ETFBTBSP) nie ma w Yahoo przed 2022, więc wynik zależy od zastępstwa — to największa niepewność.

| Zastępstwo obligacji przed 2022 | Okres | 25/35/40: rocznie | najgorszy spadek |
|---|---|---|---|
| a) obligacje euro (EUNH) w zł | 2009–2026 | +4,6% | −8,2% (2022) |
| b) obligacje euro bez waluty | 2009–2026 | +4,6% | −7,6% (2022) |
| c) obligacje USA (IEF) w zł, potem prawdziwy TBSP | 2008–2026 | +6,5% | −9,5% (2011) |
| d) obligacje USA w zł przez cały okres | 2008–2026 | +6,1% | −13,1% |
| e) bez pomocy złotego (wszystko w walutach) | 2008–2026 | +3,4% | −12,4% (2022) |

Dla porównania: same akcje świata w zł spadły o −19,6% (2008/09). W dolarach spadły o −47%: w kryzysie 2008
złoty mocno osłabł i to zamortyzowało stratę polskiego inwestora. Nie ma gwarancji, że następnym razem będzie tak samo.

**A1 (czy spadek < 10% zawsze):** NIE w każdym scenariuszu. W trzech z pięciu spadek mieścił się w 10% (−7,6% do −9,5%),
w dwóch ostrzejszych wyniósł −12,4% i −13,1%. Żaden sprawdzony podział z 20–30% akcji nie trzymał się poniżej 10%
we wszystkich scenariuszach (najlepszy 20/30/50: −10,4% do −12,3%). Sam limit 10% przy obligacjach o zmiennej
cenie nie jest gwarantowany. Rozwiązanie sprawdza A3 (obligacje detaliczne, których cena nie spada).

**A2 (przywracanie podziału co miesiąc czy raz w roku):** różnica minimalna (±0,2 pkt rocznie, spadek ±0,2 pkt).
Wniosek: wystarczy kierować wpłaty tam, gdzie brakuje, jak robi asystent. Osobne roczne przestawianie niepotrzebne.

# A3: obligacje detaliczne EDO zamiast ETF-ów obligacji (oferta MF z grudnia 2026)
EDO1236: 1. rok 5,35%, potem inflacja + 2,00%; wcześniejszy wykup 3 zł na 100 zł, nie więcej niż narosłe odsetki,
więc wartość nigdy nie spada poniżej wpłaty. COI1230: 1. rok 4,75%, potem inflacja + 1,50%, wykup 2 zł.
W symulacji EDO rośnie równo o 5% rocznie (założenie: inflacja ok. 3% + marża); spadek liczy się tylko z akcji.

| Podział | w zł: najgorszy spadek | bez pomocy złotego | rocznie (przy założeniu EDO 5%) |
|---|---|---|---|
| 25 VWCE / 75 EDO | −5,1% | −11,6% | +5,9% do +6,8% |
| **20 VWCE / 80 EDO** | **−4,1%** | **−8,8%** | +5,8% do +6,4% |
| 30 VWCE / 70 EDO | −6,1% | −14,4% | +6,1% do +7,1% |
| 25/35/40 (obecny, z ETF-ami) | −7,6% do −13,1% | −12,4% | +3,4% do +6,5% |

**Wniosek:** EDO usuwa ryzyko spadku ceny obligacji (to ono dało −12,8% w 2022). Podział 20/80 z EDO jako jedyny
zmieścił się w limicie 10% we wszystkich scenariuszach. Ograniczenia: EDO nie kupisz w XTB — tylko na IKE-Obligacje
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
