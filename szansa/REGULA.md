# Czy da się przewidzieć stratę na ETF? (reguła zapisana 25.12.2026, przed liczeniem)

**Część A, zegar zysku (opis, bez testu):** jak często trzymanie dawało zysk zależnie od czasu trzymania
(1 mies., 3 mies., 1, 2, 3, 5, 10 lat). Dane: S&P 500 miesięcznie od 1950 r. (sama cena, bez dywidend,
więc wynik jest ostrożny) oraz plan IKE 25/35/40 w złotych od 2008 r. (plan_test).

**Część B, sygnały ostrzegawcze (test):** czy sygnał na koniec miesiąca przewiduje stratę S&P 500
w następnych 12 miesiącach. Pięć sygnałów (jedna próba każdy, Bonferroni na 5):
1. cena poniżej średniej z 10 miesięcy (≈ 200 sesji),
2. zmiana z ostatnich 12 miesięcy ujemna,
3. odwrócona krzywa rentowności: ^TNX (10 lat) niższe niż ^IRX (3 mies.), od 1962 r.,
4. VIX powyżej 30, od 1990 r.,
5. wysoka wycena: cena powyżej 125% średniej z 5 lat (zastępstwo CAPE, którego Yahoo nie ma).

**Zaliczony, gdy** szansa straty z sygnałem jest o ≥10 pkt proc. wyższa niż bez sygnału, w obu
połowach okresu osobno, a dolna granica przedziału ufności (bootstrap blokami 12 miesięcy, 99%,
czyli 95% po korekcie na 5) jest powyżej zera.
**Część C (tylko dla sygnałów zaliczonych):** czy przejście do gotówki na czas sygnału daje więcej niż
trzymanie po kosztach (0,6% za każdą zmianę). Jeśli żaden sygnał nie przejdzie B, C się nie liczy.
