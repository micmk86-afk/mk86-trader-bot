# Wyniki: strategie z kanału Data Trader (22.12.2026, reguły w REGULA.md zapisane przed testem)

Dane: świece 1 h z Yahoo, 12.2024–12.2026, 6 par walutowych i 231 spółek. Wynik w R (1R = ryzyko do stopu) po kosztach.

| Strategia | Transakcje | Trafienia | Średnio na transakcję (95% przedział) | 1. rok / 2. rok | Werdykt |
|---|---|---|---|---|---|
| D1 MACD + SAR + EMA200, cel 1R | 22 875 | 49% | −0,064R [−0,093; −0,035] | −0,056 / −0,072 | nie przechodzi |
| D1 waluty | 2 163 | 50% | −0,072R [−0,123; −0,020] | | |
| D1 akcje | 20 712 | 49% | −0,063R [−0,096; −0,031] | | |
| D1 ze stopem najdalej 0,7% | 39 757 | 46% | −0,228R | | nie przechodzi |
| D3 First pullback, Fibonacci 61,8% | 20 243 | 19% | −0,817R [−1,540; −0,406] | −1,143 / −0,494 | nie przechodzi |
| D1 EURUSD 30 min, 60 dni (jak w filmie) | 44 | 52% | −0,062R [−0,344; +0,222] | | |

- D1: autor podaje 69% trafień w 100 transakcjach. W teście jest 49–52%, czyli tyle, ile daje rzut monetą przy celu 1:1,
  a koszty robią z tego stratę. Wynik ujemny w obu latach, na walutach i na akcjach.
- D3: przy celu ~2,3R potrzeba ok. 30% trafień, a jest 19%. Ciasny stop (16,8% fali) sprawia, że koszty i luki
  nocne na akcjach mocno ciągną wynik w dół. Przed kosztami na walutach wynik jest bliski zera.
- SLC nie był testowany: kluczowy wskaźnik ma ustawienia pokazane tylko na ekranie, a struktura rynku jest oceniana na oko.

Nic nie trafia do bota.
