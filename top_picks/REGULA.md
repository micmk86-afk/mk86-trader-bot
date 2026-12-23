# Test: rekomendacje „Top Picks 2027” biur maklerskich kontra WIG (zapisane 23.12.2026, przed startem)

Pytanie: czy spółki polecane na 2027 rok przez biura maklerskie dadzą więcej niż cały rynek (WIG)?
Reguły ustalone dziś, zanim znamy jakikolwiek wynik z 2027 roku. Później ich nie zmieniamy.

## Listy (źródło: artykuły BiznesRadar.pl, `listy.json`)
- **DM BOŚ** (artykuł z 14.12.2026): 9 spółek, lista pełna (9 spółek oznaczonych w artykule = 9 z raportu).
- **Erste Group** (17.12.2026): „ponad 30 spółek”; zapisane 35 oznaczonych w artykule.
- **BM mBanku** (20.12.2026): 20 spółek; w darmowej części artykułu oznaczonych jest 18, więc lista jest niepełna.
- Pełne listy są płatne (BR Premium), dlatego bierzemy spółki oznaczone tagami pod artykułem. To przybliżenie:
  tag może oznaczać spółkę tylko wspomnianą w tekście. Zaznaczamy to przy wyniku.
- Dodatkowo: **biura razem**, każda spółka raz (spółka z kilku list liczy się jeden raz).
- **Dywidendowe (pomysł C3, dopisane 23.12.2026 przed startem):** 10 spółek o najwyższej stopie dywidendy z ostatnich
  12 miesięcy (Yahoo) wśród 65 dużych spółek GPW (spółki z list biur + duże spółki z WIG20). Uwaga: ten zbiór 65 spółek
  nie jest pełnym indeksem. Liczone tak samo jak listy biur.

## Jak liczymy
- Każda lista to portfel z równymi kwotami w każdej spółce, kupiony po cenie zamknięcia ostatniej sesji 2026 roku
  i trzymany bez zmian do zamknięcia ostatniej sesji 2027 roku.
- Wynik z dywidendami (cena skorygowana Yahoo „adjclose”). WIG też liczy dywidendy, więc porównanie jest uczciwe.
- Yahoo nie podaje historii WIG, tylko bieżącą wartość, więc bot zapisuje zamknięcie WIG codziennie po sesji
  (`top_picks/wig.json`, workflow `dane-5m`). Gdyby zabrakło zapisu z ostatniej sesji 2026 roku, punktem odniesienia
  staje się ETF Beta mWIG40TR (ETFBM40TR, też z dywidendami; ma historię w Yahoo). Pokazujemy go zawsze obok WIG.
  Obie ceny bierzemy zawsze z tego samego pobrania, bo Yahoo przelicza starsze ceny skorygowane po każdej dywidendzie.
- Koszt: 0,2% za kupno i 0,2% za sprzedaż (przy darmowych prowizjach XTB do limitu i tak to ostrożne założenie).
- Spółka wycofana z giełdy w trakcie roku: od ostatniej ceny traktujemy pieniądze jako gotówkę (0%).
- Brak ceny startowej spółki: wypada z portfela, zaznaczamy to.

## Kiedy uznajemy, że lista „pobiła rynek”
- Wynik listy po kosztach jest wyższy niż wynik WIG w tym samym okresie.
- Jeden rok to mało: nawet wygrana może być przypadkiem. Dlatego podajemy też, ile spółek z listy pobiło WIG,
  i nie zmieniamy na tej podstawie planu IKE/IKZE. Wnioski dopiero, gdy wynik powtórzy się w kolejnych latach.

## Raporty
- Co miesiąc 1. dnia na Telegramie: wynik od początku roku każdej listy i WIG. Werdykt: pierwsza sesja 2028 roku.
