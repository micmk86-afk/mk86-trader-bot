"""One cost model for the live parts of the bot (konto PLN w XTB). Information, not investment advice.

Before 31.12.2026 the same costs were typed separately in several modules (komendy 1.73%, portfel 0.6% a side,
horyzonty 1.73%, lab 0.5% FX). Change them here only. Old research scripts keep the assumptions they were run with,
so that their recorded results stay reproducible; each of them names its own instrument (e.g. CFD on indices).
Conditions checked 30.12.2026: https://www.xtb.com/pl/centrum-pomocy/oplaty-i-platnosci-3/oplaty-i-prowizje-w-xtb
"""

PRZEWALUTOWANIE = 0.005      # XTB currency conversion per side (PLN account buying USD/EUR instruments)
SPREAD_ETF = 0.0005          # liquid ETF on a big exchange, per side
SPREAD_AKCJE = 0.001         # liquid stock, per side
SPREAD_CFD_AKCJE = 0.0073    # whole spread of a stock CFD (measured in the lab), i.e. round trip
PROWIZJA_PO_PROGU = 0.002    # per side above 100 000 EUR monthly turnover (minimum 10 EUR)


def strona(waluta="USD", rodzaj="akcje"):
    """Cost of one side (buy or sell) as a fraction: spread + FX conversion if the instrument is not in PLN."""
    spread = {"etf": SPREAD_ETF, "akcje": SPREAD_AKCJE, "cfd": SPREAD_CFD_AKCJE / 2}[rodzaj]
    return spread + (PRZEWALUTOWANIE if waluta != "PLN" else 0.0)


def runda(waluta="USD", rodzaj="akcje"):
    """Buy and sell together."""
    return 2 * strona(waluta, rodzaj)


# The reference round trip used across the lab and the bot's tests: stock CFD in USD from a PLN account
RUNDA_CFD_USD = runda("USD", "cfd")          # 0.0173 = 0.73% spread + 2 × 0.5% FX
STRONA_AKCJE_USD = strona("USD", "akcje")    # 0.006 = 0.1% spread + 0.5% FX (paper portfolio /kup)
