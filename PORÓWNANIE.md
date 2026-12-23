# Jak robią to inni i co z tego wzięliśmy (23.12.2026)

Przejrzane: Freqtrade (ok. 48 tys. gwiazdek na GitHubie, dokumentacja „protections” i „lookahead-analysis”),
Hummingbot, NautilusTrader, Jesse, lista „awesome-trading-bots”, poradniki „pre-live checklist”, a do planu
oszczędzania: zasada robo-doradców „nowe wpłaty przywracają podział”.

## Wzięte do projektu
| Cecha u innych | U nas | Plik |
|---|---|---|
| Ten sam kod w backteście i na żywo (Nautilus, Freqtrade) | test puszcza bota krok po kroku na prawdziwych sesjach i porównuje z backtestem; 600 sesji, 322 transakcje, 0 różnic | tests/test_bez_przyszlosci.py |
| Wykrywanie zaglądania w przyszłość („lookahead-analysis” Freqtrade) | ten sam test: bot widzi tylko zamknięte świece | tests/test_bez_przyszlosci.py |
| Automatyczne testy przy każdej zmianie (Nautilus) | workflow „testy” przy każdej zmianie kodu | .github/workflows/testy.yml |
| Ochrony „StoplossGuard”, „MaxDrawdown”, dzienny limit straty | limit −3R dziennie: wiadomość mówi „dziś już nie wchodź”; tylko obserwacja | paper.py, DECYZJA.md |
| Wielkość pozycji i limit gotówki („max open trades”, „stake amount”) | zakupy tylko za wolną gotówkę z konta 5 000 USD | paper.py |
| Realistyczne koszty | koszt 0,02% w każdej wiadomości; prowizja XTB w porównaniu | paper.py, ulepszenie_orb/ |
| Robo-doradcy: wpłaty przywracają podział, ostrzeżenia o spadku | asystent IKE/IKZE | ike.py |

## Mieliśmy wcześniej niż wielu z nich
- Reguły testu zapisane przed wynikami (Freqtrade sam ostrzega, że „hyperopt” łatwo dopasowuje do szumu).
- Przedziały ufności z losowaniem całych dni, testy walk-forward, papier przed prawdziwymi pieniędzmi.
- Sekrety tylko w ustawieniach GitHuba, nigdy w kodzie.

## Świadomie pominięte
- Optymalizacja parametrów (hyperopt) i uczenie maszynowe (FreqAI): przy naszej liczbie danych to głównie dopasowanie do szumu.
- Prawdziwe zlecenia przez API: XTB nie udostępnia już publicznego API do handlu, a werdykt i tak jeszcze nie pozwala.
- Handel na kryptowalutach, market making, arbitraż (Hummingbot): inne rynki i inne ryzyko niż Twój plan.

## Najczęstsze błędy innych i jak się przed nimi bronimy
| Błąd | Obrona |
|---|---|
| Dopasowanie do przeszłości | reguły zapisane z góry; nowe pomysły oceniane tylko na nowych sesjach |
| Zaglądanie w przyszłość | test zgodności bota na żywo z backtestem |
| Pominięte koszty i poślizg | koszty w każdej wiadomości i w werdykcie |
| Tylko dzisiejsze spółki (survivorship) | zaznaczone w wynikach testów; lista spółek bota jest stała |
| Dźwignia większa niż konto | zakupy tylko za gotówkę |
| Brak limitu strat | dzienny limit −3R w wiadomościach, limit spadku 10% w planie IKE |
