# Schemat świąteczny i wydarzeniowy: kupić przed świętem to, co ludzie kupują, sprzedać w święto
(reguła zapisana 25.12.2026, przed liczeniem)

**Dane:** dzienne ceny skorygowane o dywidendy (Yahoo), od 2000 r. (lub od debiutu) do 2025 r. włącznie.
**Okna (zawsze kupno na zamknięciu dnia wejścia, sprzedaż na zamknięciu dnia wyjścia):**

| # | Wydarzenie | Wejście | Wyjście | Instrumenty |
|---|---|---|---|---|
| 1 | Sezon prezentów (Boże Narodzenie) | 1. sesja listopada | ostatnia sesja przed 25.12 | XRT, AMZN, WMT, TGT, HAS, MAT, UPS, FDX, HSY, V, LPP.WA, CCC.WA |
| 2 | Black Friday / Cyber Monday | 10 sesji przed Świętem Dziękczynienia | Cyber Monday (poniedziałek po) | XRT, AMZN, WMT, TGT, BBY |
| 3 | Rajd św. Mikołaja | 5 ostatnich sesji grudnia | 2. sesja stycznia | SPY, QQQ, XRT, WIG20 (^WIG20 lub ETFW20L.WA) |
| 4 | Walentynki | 10 sesji przed 14.02 | ostatnia sesja przed 14.02 (lub 14.02) | HSY, MDLZ, TIF/SIG (biżuteria: SIG) |
| 5 | Wielkanoc | 10 sesji przed Wielkim Piątkiem | ostatnia sesja przed Wielkim Piątkiem | HSY, MDLZ, XRT |
| 6 | Halloween | 1. sesja października | 31.10 (ostatnia sesja października) | HSY, MDLZ |
| 7 | Dzień Singli 11.11 (Chiny) | 1. sesja października | 11.11 (ostatnia sesja do 11.11) | BABA, JD |
| 8 | „Kup na Halloween, sprzedaj w maju” | ostatnia sesja października | ostatnia sesja kwietnia | SPY, VWCE-odpowiednik (VT) |

**Miara:** zwrot w oknie minus przeciętny zwrot tego samego instrumentu w oknie tej samej długości w danym roku
(zwrot roczny × długość/252), żeby nie mylić efektu świąt ze zwykłym wzrostem rynku. Do tego zwrot surowy.
**Koszty (XTB):** akcje/ETF prawdziwe: 0% prowizji, przewalutowanie 0,5% w każdą stronę dla instrumentów nie w PLN
(1% za cały obrót). CFD: spread ok. 0,1% za obrót + koszt nocy wg tabel XTB (akcje USA ok. 8,8% rocznie × dni/365).
**Zaliczone, gdy dla danej pary wydarzenie–instrument:** (a) średni zwrot nadwyżkowy po kosztach > 0, (b) dolna granica
przedziału 95% z poprawką Bonferroniego na wszystkie pary (losowanie lat) > 0, (c) dodatni w ≥ 60% lat, (d) średnia
dodatnia osobno w latach 2000–2012 i 2013–2025. Jedna próba na parę; liczba par wpisana do rejestr.json.
Zaliczone idzie najpierw na papier (jeden pełny sezon), nie na prawdziwe pieniądze.
