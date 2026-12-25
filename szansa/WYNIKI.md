# Czy da się przewidzieć stratę na ETF? Wyniki (25.12.2026, reguła: REGULA.md)

Odstępstwo od reguły: Yahoo ma miesięczne ceny S&P 500 dopiero od 1985 r., a nie od 1950 r.

## A. Zegar zysku: jak często trzymanie dawało zysk
| Trzymanie | Plan IKE w zł (od 2008) | S&P 500 bez dywidend (od 1985) |
|---|---|---|
| 1 miesiąc | 57%, najgorzej −3,8% | 64%, najgorzej −21,8% |
| 3 miesiące | 64%, −8,6% | 70%, −30,2% |
| 1 rok | 86%, −7,9% | 80%, −44,8% |
| 2 lata | 94%, −4,8% | 86%, −47,7% |
| 3 lata | **100%**, najgorzej +1,8% | 85%, −43,4% |
| 5 lat | **100%**, +17,2% | 81%, −35,8% |
| 10 lat | **100%**, +48,0% | 93%, −40,6% |

(Plan liczony jak jednorazowa kwota; przy wpłatach co miesiąc najgorsze 5 lat to +4,7%, patrz plan_test.)

## B. Sygnały ostrzegawcze: czy przewidują stratę w kolejnych 12 miesiącach
| Sygnał | Strata z sygnałem | Bez sygnału | Różnica (1. / 2. połowa) | Przedział 99% | Wynik |
|---|---|---|---|---|---|
| Cena poniżej średniej z 10 mies. | 29% | 18% | +11,0 (+16,6 / +4,6) | [−17,1; +40,0] | ❌ |
| Spadek w ostatnich 12 mies. | 29% | 18% | +10,3 (+21,4 / −1,6) | [−20,1; +44,4] | ❌ |
| Odwrócona krzywa rentowności | 20% | 20% | +0,6 (+63,8 / −9,2) | [−24,6; +47,9] | ❌ |
| VIX powyżej 30 | 12% | 20% | −8,2 (−4,7 / −8,4) | [−25,4; +12,0] | ❌ |
| Cena >125% średniej z 5 lat | 21% | 18% | +3,0 (−3,8 / +10,2) | [−17,4; +28,7] | ❌ |

**Żaden sygnał nie przeszedł testu**, więc część C (wychodzenie do gotówki) się nie liczy. Trend i momentum
podnoszą szansę straty z ok. 18% do 29%, ale tylko w części lat i z ogromną niepewnością. Nawet z sygnałem
w 71% przypadków rok kończył się zyskiem, więc wyjście z rynku częściej szkodzi, niż pomaga (zgodnie z
testem trendu 200 dni z 20.12). Ciekawostka: przy VIX powyżej 30, czyli gdy wszyscy się boją, strata zdarzała
się **rzadziej** niż zwykle.

## Wniosek
Momentu zysku i straty nie da się wiarygodnie zgadnąć. Da się za to wiedzieć, że **szansa rośnie z czasem**:
plan IKE nie stracił w żadnym 3-letnim okresie od 2008 r. Zamiast zgadywać, trzymaj się planu przez cały
horyzont. W bocie: `/szansa` (odświeżane w pierwszy piątek miesiąca).
