# Sterowanie ryzykiem według zmienności w planie IKE (reguła zapisana 25.12.2026, przed liczeniem)

Źródło pomysłu: Moreira i Muir (2017), „Volatility-Managed Portfolios”: mniej akcji, gdy rynek jest nerwowy.
Późniejsze powtórki badania poza próbą dały dla rynku akcji wynik niejednoznaczny, więc sprawdzamy to sami.

**Dane:** portfel IKE z ike_historia/test.py, wariant „c”: akcje świata ACWI w złotych, obligacje IEF w złotych do
debiutu ETFBTBSP, potem prawdziwy ETFBTBSP, euro-gotówka XEON w złotych; 2008–2026, ceny dzienne.
**Wariant badany:** co miesiąc udział akcji = 25% × (zmienność docelowa / zmienność akcji z ostatnich 21 sesji),
obcięty do przedziału 12,5–35%. Zmienność docelowa = mediana zmienności 21-sesyjnej ze wszystkich wcześniejszych dni
(bez zaglądania w przyszłość). Reszta dzielona między obligacje i euro-gotówkę w proporcji 35:40.
**Punkty odniesienia:** (1) stały podział 25/35/40, co miesiąc; (2) stały podział z takim samym średnim udziałem akcji
jak w wariancie badanym.
**Koszty:** od każdej zmiany udziału akcji 0,6% obrotu (przewalutowanie 0,5% + spread 0,1%).
**Zaliczone, gdy:** wariant badany ma mniejszy największy spadek niż (1) i (2) oraz wynik roczny nie niższy niż (2)
o więcej niż 0,2 pkt proc., i to osobno w latach 2008–2016 i 2017–2026. Jedna próba (rejestr: prob 1).
