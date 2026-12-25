# Pierwsza wpłata na IKE w XTB: ściąga krok po kroku (11.01.2027)

Plan: 500 zł miesięcznie, podział 25% VWCE / 35% ETFBTBSP / 40% ETFBCASH (decyzja z 24.12.2026, od 25.12.2026 ETFBCASH zamiast XEON, DECYZJA.md).

## Dzień przed (piątek 08.01 albo dzień roboczy przed 11.01)
1. Bot przypomni o przelewie. Wejdź w aplikację XTB, wybierz **rachunek IKE** (nie zwykły rachunek!) i **Wpłać**.
2. Wpłać 500 zł z własnego konta (szybki przelew albo BLIK, jeśli aplikacja go proponuje). Pieniądze z innego konta
   niż Twoje mogą zostać zwrócone.
3. Sprawdź, czy wpłata trafiła na **IKE**: tylko wtedy liczy się do limitu i ulgi podatkowej.

## Dzień wpłaty (11.01, rano)
4. Bot przyśle wiadomość z planem zakupu: ile sztuk każdego ETF-u i po jakiej cenie.
5. Kupuj po otwarciu giełd, najlepiej między **10:00 a 16:00**, gdy obrót jest największy i spread najmniejszy.
6. Dla każdego ETF-u na rachunku IKE: wyszukaj symbol, **Kup**, typ zlecenia **z limitem**, wpisz liczbę sztuk albo
   kwotę i cenę limitu z wiadomości bota (albo o grosz wyżej), potwierdź.
   - **ETFBTBSP** (GPW, w złotych): mały obrót, więc zawsze z limitem.
   - **VWCE** (giełda w Niemczech, w euro): XTB przewalutuje złote na euro (opłata ok. 0,5%).
   - **ETFBCASH** (Beta ETF Obligacji 6M, GPW, w złotych): bez przewalutowania.
7. Gdy zlecenie się nie wykona w kilka minut, nie goń ceny. Podnieś limit o grosz albo poczekaj do popołudnia.

## Po zakupie
8. Napisz botu na Telegramie **/kupione** (gdy kupiłeś dokładnie to, co podpowiedział), albo z kwotami w złotych,
   jeśli wyszło inaczej, np. `/kupione VWCE 125 TBSP 175 CASH 200`. Po @ możesz dopisać cenę w złotych, po której
   naprawdę kupiłeś, np. `VWCE 125@612,40`, a bot pokaże różnicę względem swojej ceny.
9. Sprawdź **/ike**: pokaże stan portfela. Dane są prywatne (nie trafiają do publicznego repozytorium), a w niedzielę
   dostaniesz ich kopię na Telegram.

## Zanim zaczniesz
- Sprawdź **/poduszka**: poza IKE powinny być odłożone 3–6 miesięcy wydatków. Do IKE idą tylko pieniądze, których
  przez lata nie potrzebujesz.

## Czego nie robić
- Nie kupuj na zwykłym rachunku ani CFD: tylko prawdziwe ETF-y na rachunku IKE.
- Nie ustawiaj stop-lossów na ETF-ach w IKE.
- Nie sprawdzaj konta codziennie: wystarczy raport miesięczny bota.
- Nie zmieniaj podziału po spadku w pierwszym tygodniu (patrz /kryzys).

Komenda **/pierwsza** wysyła tę ściągę na Telegram.
