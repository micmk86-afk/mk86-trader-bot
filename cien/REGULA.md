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
