"""Brama czasu sesji NYSE (plik użytkownika, z poprawkami: domknięty nawias i ostrzeżenie poza 2026–2027).

GitHub Actions uruchamia cron w UTC i nie zna strefy America/New_York. Cron może być szeroki,
a te funkcje decydują, czy giełda jest otwarta, kiedy zamyka (święta, skrócone sesje)
i o której w Warszawie jest otwarcie plus 15 minut.
"""

from __future__ import annotations

import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

NOWY_JORK = ZoneInfo("America/New_York")
WARSZAWA = ZoneInfo("Europe/Warsaw")
LATA_W_KALENDARZU = {2026, 2027}

# Dni zamknięcia NYSE 2026 i 2027 (kalendarz świąt NYSE Group).
ZAMKNIETE = {
    date(2026, 1, 1), date(2026, 1, 19), date(2026, 2, 16), date(2026, 4, 3), date(2026, 5, 25),
    date(2026, 6, 19), date(2026, 7, 3), date(2026, 9, 7), date(2026, 11, 26), date(2026, 12, 25),
    date(2027, 1, 1), date(2027, 1, 18), date(2027, 2, 15), date(2027, 3, 26), date(2027, 5, 31),
    date(2027, 6, 18), date(2027, 7, 5), date(2027, 9, 6), date(2027, 11, 25), date(2027, 12, 24),
}

# Wcześniejsze zamknięcie o 13:00 czasu Nowego Jorku.
WCZESNIEJSZE_ZAMKNIECIE = {
    date(2026, 11, 27): time(13, 0),
    date(2026, 12, 24): time(13, 0),
    date(2027, 11, 26): time(13, 0),
}

_ostrzezono = set()


def granice_sesji(dzien: date) -> tuple[time, time] | None:
    if dzien.year not in LATA_W_KALENDARZU and dzien.year not in _ostrzezono:
        _ostrzezono.add(dzien.year)
        print("UWAGA: kalendarz świąt NYSE nie obejmuje roku %d; dopisz daty w harmonogram_czas.py"
              % dzien.year, file=sys.stderr)
    if dzien.weekday() >= 5 or dzien in ZAMKNIETE:
        return None
    return time(9, 30), WCZESNIEJSZE_ZAMKNIECIE.get(dzien, time(16, 0))


def w_sesji_po_zakresie(teraz: datetime, minuty_zakresu: int = 15) -> bool:
    """True dopiero po pełnych 15 minutach od otwarcia i przed zamknięciem."""
    if teraz.tzinfo is None:
        raise ValueError("czas musi mieć strefę")
    lokalnie = teraz.astimezone(NOWY_JORK)
    granice = granice_sesji(lokalnie.date())
    if granice is None:
        return False
    otwarcie, zamkniecie = granice
    start = datetime.combine(lokalnie.date(), otwarcie, NOWY_JORK) + timedelta(minutes=minuty_zakresu)
    koniec = datetime.combine(lokalnie.date(), zamkniecie, NOWY_JORK)
    return start <= lokalnie < koniec


def warszawa_od_otwarcia_plus(dzien: date, minuty: int = 15) -> datetime | None:
    """Godzina w Warszawie, o której w dany dzień Nowy Jork ma otwarcie plus 15 min."""
    granice = granice_sesji(dzien)
    if granice is None:
        return None
    otwarcie, _zamkniecie = granice
    moment = datetime.combine(dzien, otwarcie, NOWY_JORK) + timedelta(minutes=minuty)
    return moment.astimezone(WARSZAWA)
