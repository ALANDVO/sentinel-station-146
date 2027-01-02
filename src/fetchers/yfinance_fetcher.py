"""Yfinance fetcher for multi-market stock data.

Routes data requests through yfinance with market-aware handling.
Supports .NS, .T, .JP, .KR, .KS suffix markets.
"""

import yfinance as yf
from src.services.market_symbol_utils import (
    parse_symbol,
    get_symbol_currency,
    get_symbol_market,
    is_ns_symbol,
    is_jp_symbol,
    is_kr_symbol,
)
from src.services.stock_code_utils import normalize_code


def fetch_daily_bars(symbol: str, period: str = "1d", interval: str = "1d"):
    """Fetch daily price bars for a symbol.

    Routes through yfinance. For .NS symbols, metadata (market, currency)
    is attached to the result.

    Args:
        symbol: Stock symbol (e.g., 'RELIANCE.NS')
        period: Time period ('1d', '1mo', '6mo', '1y', '5y', 'max')
        interval: Data interval ('1d', '1wk', '1mo')

    Returns:
        Dict with keys: 'symbol', 'market', 'currency', 'data' (OHLCV DataFrame),
        'metadata' (extra info)
    """
    market_code, base, meta = parse_symbol(symbol)
    currency = meta.get("currency", "") if meta else ""

    ticker = yf.Ticker(symbol)
    hist = ticker.history(period=period, interval=interval)

    result = {
        "symbol": symbol,
        "market": market_code or "",
        "currency": currency,
        "data": hist,
        "metadata": {
            "source": "yfinance",
            "period": period,
            "interval": interval,
        },
    }

    # Attach market-specific metadata if recognized
    if market_code == "in":
        result["metadata"]["currency"] = "INR"
        result["metadata"]["exchange"] = "NSE"
        # NIFTY 50 and SENSEX indices
        result["metadata"]["nifty_50"] = "^NSEI"
        result["metadata"]["sensex"] = "^BSESN"
    elif market_code == "jp":
        result["metadata"]["currency"] = "JPY"
        result["metadata"]["exchange"] = "TSE"
    elif market_code == "kr":
        result["metadata"]["currency"] = "KRW"
        result["metadata"]["exchange"] = "KOSPI/KOSDAQ"

    return result


def fetch_quotes(symbol: str):
    """Fetch current quote data for a symbol.

    Args:
        symbol: Stock symbol (e.g., 'RELIANCE.NS')

    Returns:
        Dict with keys: 'symbol', 'market', 'currency', 'quote' (price info),
        'metadata'
    """
    market_code, base, meta = parse_symbol(symbol)
    currency = meta.get("currency", "") if meta else ""

    ticker = yf.Ticker(symbol)
    info = ticker.info

    quote = {
        "symbol": symbol,
        "market": market_code or "",
        "currency": currency,
        "quote": {
            "price": info.get("regularMarketPrice", None),
            "change": info.get("regularMarketChange", None),
            "change_percent": info.get("regularMarketChangePercent", None),
            "volume": info.get("volume", None),
            "market_cap": info.get("marketCap", None),
        },
        "metadata": {
            "source": "yfinance",
        },
    }

    # Attach market-specific metadata if recognized
    if market_code == "in":
        quote["metadata"]["currency"] = "INR"
        quote["metadata"]["exchange"] = "NSE"
    elif market_code == "jp":
        quote["metadata"]["currency"] = "JPY"
        quote["metadata"]["exchange"] = "TSE"
    elif market_code == "kr":
        quote["metadata"]["currency"] = "KRW"
        quote["metadata"]["exchange"] = "KOSPI/KOSDAQ"

    return quote


def route_symbol(symbol: str) -> dict:
    """Route a symbol for processing, returning market awareness info.

    Args:
        symbol: Stock symbol

    Returns:
        Dict with 'market', 'currency', 'normalized', 'suffix_recognized'
    """
    market_code, base, meta = parse_symbol(symbol)
    normalized = normalize_code(symbol)
    suffix_recognized = market_code is not None

    return {
        "symbol": symbol,
        "market": market_code or "unknown",
        "currency": meta.get("currency", "") if meta else "",
        "normalized": normalized,
        "suffix_recognized": suffix_recognized,
        "suffix": meta.get("suffix", "") if meta else "",
    }
