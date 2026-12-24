# Jak badać i skanować rynek krok po kroku (wersja sprawdzona na danych, 24.12.2026)

Popularne poradniki (np. „rutyna skanowania 15–30 minut dziennie”) radzą codziennie szukać spółek z wybiciem,
luką, wyprzedaniem RSI albo złotym krzyżem. Sprawdziliśmy to na danych (skaner/WYNIKI.md, raporty/WYNIKI.md,
sklepy/WYNIKI.md, ulepszenie_orb/cechy_wynik.txt): **żadna z tych reguł nie dała przewagi po kosztach**, która
powtórzyłaby się na nowych latach i na innym rynku. Dlatego rutyna poniżej służy do rozumienia rynku i pilnowania
ryzyka, a nie do szukania „pewnych” wejść.

## Rutyna (ok. 15 minut, robi ją bot – Ty tylko czytasz)
1. **🚦 Środowisko rynku** (/rynki, rano): trend S&P 500, ile sektorów rośnie, VIX. Odpowiada na pytanie
   „czy jest spokojnie, czy nerwowo”. Przy 🔴 lub VIX ≥ 25 ruchy są większe – mniejsze pozycje, nie więcej transakcji.
2. **📅 Katalizatory** (/katalizatory): decyzje Fed, EBC, RPP w najbliższych dniach. W te dni rynek rusza się mocniej;
   bot mierzy po każdym, o ile (katalizatory/reakcje.json).
3. **🇵🇱 Polska** (w /rynki): inflacja i sprzedaż w sklepach – tło dla złotego i IKE.
4. **🗣 Nastroje** (/nastroje): czy komentarze to tylko echo kursu, czy coś wyprzedzają (ocena po 60 sesjach).
5. **📐 Szanse bota** (/szanse): wartość oczekiwana, symulacja miesiąca. Dopóki jest ujemna – tylko papier.
6. **💰 IKE** (/ike): czy wpłata w tym miesiącu zrobiona i czy podział nie odjechał.

## Zasady, które wynikają z testów
- Najpierw reguła na piśmie, potem liczenie. Wynik sprawdzony na latach, których reguła „nie widziała”.
- Zawsze po kosztach (spread, poślizg, prowizja XTB powyżej 100 tys. EUR obrotu, podatek Belki).
- Przy wielu próbach któraś wyjdzie dobrze przypadkiem: liczymy przedziały ufności z poprawką.
- Sprawdzamy na drugim rynku (USA i GPW). Reguła RSI < 30 przeszła w USA, ale na GPW dała −0,8% – odrzucona.
- Uwaga na dane: Yahoo przy „całej historii” podaje ceny miesięczne zamiast dziennych (poprawione 24.12).
- Forum i komentarze to głównie szum; jeśli coś w nich jest, pokaże to test nastrojów, nie przeczucie.

## Co naprawdę działa w długim terminie (i jest w planie IKE)
Regularne wpłaty, szeroki ETF, niskie koszty, podział dopasowany do akceptowanego spadku, brak podatku w IKE.

## Jak postawić bota od zera (7.10)
1. Sklonuj repozytorium (albo jego kopię) na swoje konto GitHub; wszystko działa w GitHub Actions, bez serwera.
2. W Settings → Secrets → Actions dodaj: `TELEGRAM_BOT_TOKEN` (nowy token od @BotFather) i `TELEGRAM_CHAT_ID`
   (id grupy). Opcjonalnie `TELEGRAM_CHAT_ID_IKE` (osobna grupa na IKE) i sekrety WhatsApp (od stycznia).
3. W Actions włącz workflowy; pierwszy test: Actions → paper-signals → Run workflow → job `demo`.
4. Stan (portfel IKE, dziennik, papier) jest w `paper/` i `status/`; kopię sprawdza `python3 kopia.py --sprawdz`.
5. Zależności: patrz `requirements.txt` (bot działa na samym Pythonie; biblioteki instalują tylko zadania, które ich
   potrzebują). Testy: `python3 tests/test_ike.py` i pozostałe w `tests/`, próba IKE: `python3 tests/proba_generalna.py`.
