# Nauka przewidywania rynków na prawdziwych danych (reguła zapisana 26.12.2026, przed liczeniem)
Rynki (10): SPY, QQQ, ACWI, ^GDAXI, ETFBW20TR.WA, BTC-USD, ETH-USD, GLD, EURPLN=X, PLN=X. Horyzonty (3): 1 dzień, 5 dni, 21 dni (sesji). Razem 30 testów.
Cechy (tylko z przeszłości): wynik 1/5/21/63/252 sesji, zmienność 20 sesji, odległość od SMA50 i SMA200, RSI14, dzień tygodnia; dla rynków USA także VIX.
Model: regresja logistyczna (scikit-learn, standaryzacja). **Uczenie krokowe:** model uczony na wszystkich latach do roku Y-1, prognozuje cały rok Y,
dla Y od (pierwszy rok danych + 5) do 2026; nigdy nie widzi danych, które prognozuje. Odstęp = horyzont (bez nakładania etykiet).
Miary na prognozach poza próbą: trafność kierunku vs (a) „zawsze w górę” (b) 50%; wynik Briera vs szansa bazowa z danych uczących;
strategia „kup na horyzont, gdy p > 0,55, inaczej gotówka” po kosztach (0,1% na stronę; krypto 0,2%) vs trzymanie.
**Zaliczony rynek×horyzont:** trafność wyższa niż „zawsze w górę” z z > 3,1 (Bonferroni dla 30), ten sam znak przewagi w 1. i 2. połowie lat testowych,
i Brier lepszy od szansy bazowej. Tylko zaliczone kombinacje mogą trafić do prognoz dziennych w laboratorium jako „sygnał”; pozostałe są pokazywane jako „bez przewagi”.
Na żywo: od dziś codziennie prognoza dla wszystkich 30 kombinacji zapisana z datą (lab/prognozy_log.json) i oceniana automatycznie po upływie horyzontu.
