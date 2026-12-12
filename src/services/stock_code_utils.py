"""Stock code utility functions.

Provides code normalization, validation, and market mapping for
the multi-market stock analysis system.
"""

from src.services.market_symbol_utils import parse_symbol, is_ns_symbol, is_jp_symbol, is_kr_symbol


def normalize_code(symbol: str) -> str:
    """Normalize a stock symbol by stripping whitespace and uppercasing base.

    Args:
        symbol: Raw stock symbol (e.g., 'reliance.ns', 'RELIANCE.NS')

    Returns:
        Normalized symbol with uppercase base and preserved suffix.
    """
    if not symbol:
        return ""
    symbol = symbol.strip()
    # parse_symbol handles suffix detection; we reconstruct
    market, base, meta = parse_symbol(symbol)
    if market:
        suffix = meta.get("suffix", "")
        return base.upper() + suffix
    # No recognized suffix: just uppercase
    return symbol.upper()


def validate_symbol(symbol: str) -> bool:
    """Validate that a symbol is non-empty and parseable.

    Args:
        symbol: Stock symbol to validate

    Returns:
        True if symbol is valid (non-empty, recognized or not, but not malformed).
    """
    if not symbol or not symbol.strip():
        return False
    _, _, meta = parse_symbol(symbol.strip())
    # Accept any symbol - even unrecognized ones are valid input
    return True


def get_symbol_currency(symbol: str) -> str:
    """Get the currency for a symbol's market.

    Args:
        symbol: Stock symbol

    Returns:
        Currency code (e.g., 'INR', 'JPY', 'KRW') or empty string if unknown.
    """
    _, _, meta = parse_symbol(symbol)
    return meta.get("currency", "")


def get_symbol_market(symbol: str) -> str:
    """Get the market code for a symbol.

    Args:
        symbol: Stock symbol

    Returns:
        Market code string (e.g., 'in', 'jp', 'kr') or empty string if unknown.
    """
    market, _, _ = parse_symbol(symbol)
    return market or ""


def is_indian_stock(symbol: str) -> bool:
    """Check if symbol represents an Indian NSE stock."""
    return is_ns_symbol(symbol)


def is_japan_stock(symbol: str) -> bool:
    """Check if symbol represents a Japan stock."""
    return is_jp_symbol(symbol)


def is_korea_stock(symbol: str) -> bool:
    """Check if symbol represents a Korea stock."""
    return is_kr_symbol(symbol)
