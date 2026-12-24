# Warianty bota ORB w cieniu (zapisane 24.12.2026, przed pierwszą sesją, którą liczą)

Bot handluje (na papierze) dalej według reguły bazowej. W cieniu, bez żadnych sygnałów na grupę, liczymy na tych
samych sesjach (od 28.12.2026, pierwsza sesja po zapisaniu reguł; 24.12 to skrócona sesja w przeddzień świąt) i tych
samych 20 spółkach kandydatów z wcześniejszych testów. Wszystkie dane: zapisane świece 5-minutowe (data-5m).

| Wariant | Opis |
|---|---|
| V0 baza | reguła bota bez zmian (punkt odniesienia) |
| V1 filtr rynku | tylko gdy S&P 500 zamknął poprzedni dzień nad średnią z 20 dni (B2) |
| V2 godzina 11 | tylko gdy pierwsze wybicie dnia wypada 11:00–11:59 w Nowym Jorku (najlepsza godzina w historii) |
| V3 czwartek | tylko w czwartki (najlepszy dzień w historii) |
| V4 gra na spadek | wybicie w dół z zakresu, lustrzane odbicie reguły (B7) |
| V5 limit portfela | baza, ale najwyżej 2 pozycje z jednej branży dziennie i koniec wejść po −3R w danym dniu (pomysł 8; przybliżenie: liczą się transakcje wcześniejsze w kolejności wejść) |
| V6 środowisko | tylko w dni, gdy światło środowiska z poprzedniego zamknięcia jest 🟢 (pomysł 7: trend S&P 500, sektory, VIX) |

**Ocena po 60 sesjach** (ok. marca 2027): średni wynik w R na transakcję po kosztach 0,02% na stronę, przedział z
losowania całych dni z poprawką na 6 wariantów (99,2%). **Zaliczony** wariant musi mieć przedział cały powyżej zera
**i** średnią wyższą niż V0. Przy zaliczeniu wariant może zastąpić regułę dopiero po zapisaniu tego w DECYZJA.md
i dalszym papierze. Wynik dopisujemy do rejestr.json.

## Dopisek 24.12.2026 (przed pierwszą sesją cienia 28.12, przed jakimikolwiek danymi)
- **V7 – połowa na 1R:** to samo wejście co V0; połowa pozycji zamykana na +1R, stop reszty przesuwany na cenę
  wejścia, cel reszty 2R, zamknięcie o 15:55 (12:55 w krótkie dni). Koszt jak w V0.
- **V8 – wysoki obrót:** tylko transakcje V0, w których obrót pierwszych 15 minut jest co najmniej 2 razy większy
  niż mediana z 20 poprzednich sesji tej spółki (co najmniej 10 sesji historii).
- Przy ośmiu wariantach przedział liczony na poziomie 99,375% (poprawka Bonferroniego), reszta reguły bez zmian.
- **Indeksy XTB (pomysły 1.1, 1.2):** to samo ORB tylko na kupno na DE40 (DAX, zakres 9:00–9:15 we Frankfurcie,
  wejścia do 16:00, zamknięcie 17:25) i US500 (S&P 500, godziny jak V0). Stop w połowie zakresu, cel 2R, koszt
  0,005% na stronę (spread CFD w XTB). Od 28.12.2026, ocena po 60 sesjach na każdym indeksie: zaliczony, gdy
  dolna granica przedziału 99,375% (losowanie dni) jest powyżej zera. Wynik w cien/indeksy.json.
- **V9 – AI odrzuca słabe sygnały:** model z ai_filtr/ (meta-etykietowanie, wynik testu: ai_filtr/wynik.txt) uczony na
  wszystkich sesjach do 22.12.2026, bez dalszych zmian; bierze tylko transakcje z przewidywaną szansą zysku w górnych
  30% (próg z sesji uczenia). Przy dziewięciu wariantach przedział 99,444%. Zaliczony jak pozostałe: dolna granica > 0
  i średnia wyższa niż V0.
