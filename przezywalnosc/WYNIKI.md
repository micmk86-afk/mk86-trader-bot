# Wynik: błąd przeżywalności (24.12.2026, reguła w przezywalnosc/REGULA.md)

- Na 30.12.2016 w S&P 500 było 505 spółek. Dla 113 (22%) Yahoo nie ma dziś danych pod tamtym symbolem (przejęcia,
  wycofania, zmiany nazw). Już to pokazuje, ile spółek „znika” w 10 lat.
- **P1:** średni zwrot 2017–2026: dzisiejsze duże spółki z naszych testów **+567%**, cały skład z 2016 r. (te
  z danymi) **+240%** (mediany: +229% wobec +149%). Testy na „dzisiejszych zwycięzcach” zawyżały wyniki ponad
  dwukrotnie, a grupa B jest nadal zawyżona (brakuje tych 22%).
- **P2:** reguła RSI < 30 na uczciwej liście od 2021: 5 144 sygnały, **−0,03%** po kosztach ponad SPY
  [95%: −0,56%; +0,55%] → **niezaliczona**. Wynik S3 w USA (+0,84%) był złudzeniem błędu przeżywalności,
  co zgadza się z wynikiem na GPW (−0,80%).

**Wniosek na przyszłość:** każdy test na pojedynczych spółkach z USA robimy na składzie indeksu z początku okresu
(przezywalnosc/test.py: sklad()), a nie na dzisiejszej liście.
