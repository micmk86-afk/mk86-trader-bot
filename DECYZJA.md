# Reguła decyzji: ustalona 20.12.2026, przed pierwszym papierowym sygnałem

Ta reguła rozstrzyga, czy wpłacić prawdziwe pieniądze. Nie zmieniamy jej po zobaczeniu wyników, bo wtedy przestaje cokolwiek znaczyć.

## Co testujemy
- **ORB** z paczki day-trader-skill bez zmian: zakres 15 minut, stop w środku zakresu, cel 2R, zamknięcie do 15:55 NY. Testujemy na 20 spółkach (lista w `paper.py`), papierowo, przy ryzyku 50 USD na transakcję i koncie 5 000 USD.
- Nie przełączamy się na wariant, który najlepiej wyszedł w backteście. W teście walk-forward taki wybór się nie utrzymał (przegrał na nowych danych), więc byłoby to dopasowanie do szumu.

## Werdykt (`verdict.py`, co miesiąc 28-go, pierwszy 28.01.2027)
| Werdykt | Warunek |
|---|---|
| **TAK (mała kwota)** | co najmniej 250 zamkniętych transakcji, średni wynik po kosztach 0,02% > 0 z 95% przedziałem ufności całym powyżej zera, **i** konto papierowe pobiło SPY w tym samym czasie |
| **NIE** | 95% przedział ufności średniego wyniku po kosztach cały poniżej zera |
| **CZEKAJ** | wszystko inne |

Nawet przy „TAK”: tylko kwota, której stratę zniesiesz, tylko konto w USD (nie przewalutowanie PLN w XTB), dalej z limitem straty dziennej i nigdy na CFD.

## Ile to potrwa
Na 20 spółkach wypada ok. 10 sygnałów ORB na sesję, czyli ok. 200 transakcji miesięcznie.
- **Koniec stycznia 2027:** ok. 250–290 transakcji. To wystarczy, żeby wykryć wyraźną przewagę (średnio co najmniej +0,13R) albo wyraźną stratę.
- **Przewaga rzędu +0,05R** potrzebuje ok. 2 000 transakcji, czyli około 10 miesięcy.
- **Rotacja ETF** zmienia się raz w miesiącu. Uczciwa ocena wymaga lat, nie miesięcy.

Backtest (7 436 transakcji) dał −0,06R. Najbardziej prawdopodobny styczniowy werdykt to więc „CZEKAJ” albo „NIE”.

## Dodane 20.12.2026: nastroje z wiadomości i mediów społecznościowych
`sentiment.py` zapisuje przy każdym sygnale KUPNO nastrój: nagłówki Yahoo Finance oraz odsetek byków i niedźwiedzi na StockTwits. Codziennie przed otwarciem zbiera też nastroje dla wszystkich 20 spółek.

**Nastroje nie zmieniają reguły powyżej.** Z darmowych źródeł nie ma historii, więc nie dało się ich przetestować wstecz. Werdykt pokazuje tylko średni wynik transakcji z nastrojem pozytywnym, neutralnym i negatywnym.

Pytanie dodatkowe, ustalone z góry: czy transakcje z nastrojem pozytywnym wypadają lepiej niż z negatywnym? Odpowiedź uznamy dopiero przy co najmniej 100 transakcjach w każdej grupie. Dopiero wtedy warto rozważyć filtr nastrojów, i to jako nową regułę testowaną od zera.
