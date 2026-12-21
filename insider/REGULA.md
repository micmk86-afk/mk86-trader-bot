# Test: zakupy akcji przez insiderów (zapisane 21.12.2026, przed obejrzeniem wyników)

Źródło: SEC, kwartalne zbiory Form 3/4/5 (www.sec.gov, insider-transactions-data-sets), 2021Q1–2026Q1.

## Sygnał
- Formularz 4, transakcja kodu P (zakup na rynku), nabycie (A), akcje zwykłe.
- Kupujący to członek zarządu lub rady (Officer albo Director). Sam właściciel ponad 10% się nie liczy.
- Cena co najmniej 5 USD, zgłoszenie najwyżej 5 dni po transakcji.
- Suma zakupów danej spółki w dniu zgłoszenia co najmniej 100 000 USD.
- Wariant „grupowy”: co najmniej 2 różnych insiderów kupiło w ciągu 30 dni do dnia zgłoszenia.

## Transakcja
- Kupno po cenie otwarcia pierwszej sesji po dniu zgłoszenia.
- Sprzedaż po cenie zamknięcia po 63 sesjach (ok. 3 miesiące). Wariant dodatkowy: 126 sesji.
- Ta sama spółka nie wchodzi ponownie, dopóki poprzednia pozycja trwa.
- Wynik liczony względem SPY w tym samym okresie (nadwyżka nad rynkiem).
- Koszt: 0,1% za kupno i sprzedaż razem (konto w USD). Wariant XTB w PLN: 1,1%.

## Werdykt
- Przedział ufności 95% z losowania całych miesięcy (zdarzenia z jednego miesiąca są powiązane).
- „Działa”, jeśli dolna granica przedziału nadwyżki nad SPY po kosztach jest powyżej zera, w obu połowach okresu (2021–2023 i 2024–2026).
- Ograniczenie: Yahoo nie ma notowań spółek wycofanych z giełdy. Udział zdarzeń bez notowań zostanie podany. Wynik sprawdzony osobno na dużych spółkach z tickers.txt, gdzie ten problem jest mały.
