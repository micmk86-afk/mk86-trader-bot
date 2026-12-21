"""US macro release days that move the whole market (informational; recorded with each paper trade).

Dates as published by the Federal Reserve and the BLS (FOMC dates for 2027 are tentative until
confirmed), taken from an open-source ORB bot's calendar read 2026-10-28. Update yearly.
"""
FOMC = {"2026-12-09", "2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09", "2027-07-28",
        "2027-09-15", "2027-10-27", "2027-12-08"}          # decision day, 14:00 New York time
CPI = {"2026-12-10", "2027-01-13", "2027-02-11", "2027-03-10", "2027-04-13", "2027-05-12",
       "2027-06-10", "2027-07-14", "2027-08-11", "2027-09-14", "2027-10-14", "2027-11-10", "2027-12-10"}
JOBS = {"2026-12-04", "2027-01-08", "2027-02-05", "2027-03-05", "2027-04-02", "2027-05-07",
        "2027-06-04", "2027-07-02", "2027-08-06", "2027-09-03", "2027-10-08", "2027-11-05", "2027-12-03"}


import datetime as _dt
from zoneinfo import ZoneInfo as _Z


def _pl(day, hh, mm):
    t = _dt.datetime.combine(_dt.date.fromisoformat(day), _dt.time(hh, mm), _Z("America/New_York"))
    return t.astimezone(_Z("Europe/Warsaw")).strftime("%H:%M")


def events(day):
    """Names of the macro releases on an ISO date, e.g. ['decyzja Fed']."""
    out = []
    if day in FOMC: out.append("decyzja Fed o stopach (%s czasu PL)" % _pl(day, 14, 0))
    if day in CPI: out.append("inflacja CPI (%s czasu PL)" % _pl(day, 8, 30))
    if day in JOBS: out.append("raport z rynku pracy (%s czasu PL)" % _pl(day, 8, 30))
    return out
