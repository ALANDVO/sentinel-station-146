"""Market symbol utility functions for multi-market stock analysis.

Supports recognition of market suffixes for different exchanges.
Currently implements .NS (India/NSE), .T (Japan), .KR/.KS (Korea), and traditional yfinance suffixes.
"""

# Market registry: suffix -> (market_code, currency, notes)
# Priority order: .NS first (India), then .T/.JP (Japan), then .KR/.KS (Korea)
# .NS is checked first to ensure India priority
MARKET_REGISTRY = {
    # India - highest priority
    ".NS": ("in", "INR", "India NSE equity market via yfinance"),
    # Japan - both .T (yfinance standard) and .JP supported
    ".T": ("jp", "JPY", "Japan TSE via yfinance standard suffix"),
    ".JP": ("jp", "JPY", "Japan equity market via yfinance"),
    # Korea - both .KR (KOSPI) and .KS supported
    ".KR": ("kr", "KRW", "Korea KOSPI via yfinance"),
    ".KS": ("kr", "KRW", "Korea KOSPI alternative suffix"),
}

# Priority order for suffix checking: .NS first, then Japan suffixes, then Korea
_SORTED_SUFFIXES = [".NS", ".T", ".JP", ".KR", ".KS"]

# Also maintain length-descending fallback
_SORTED_BY_LENGTH = sorted(MARKET_REGISTRY.keys(), key=len, reverse=True)


def parse_symbol(symbol: str):
    """Parse a symbol and return (market_code, base_symbol, metadata).

    Args:
        symbol: Stock symbol, may include exchange suffix (e.g., RELIANCE.NS)

    Returns:
        Tuple of (market_code, base_symbol, metadata_dict).
        Returns (None, symbol, {}) for unrecognized symbols.
    """
    if not symbol:
        return None, None, {}

    # Check for known suffixes in priority order (.NS first)
    # Case-insensitive match: compare lowercased symbol end against lowercased suffix
    symbol_lower = symbol.lower()
    for suffix in _SORTED_SUFFIXES:
        if symbol_lower.endswith(suffix.lower()):
            market_code, currency, notes = MARKET_REGISTRY[suffix]
            # Preserve original case for base symbol
            base = symbol[: -len(suffix)]
            metadata = {"currency": currency, "suffix": suffix, "market": market_code, "notes": notes}
            return market_code, base, metadata

    # No recognized suffix
    return None, symbol, {}


def get_market_info(suffix: str):
    """Get market registration info for a given suffix.

    Args:
        suffix: Exchange suffix string (e.g., '.NS', '.T', '.JP')

    Returns:
        Tuple of (market_code, currency, notes) or (None, None, None) if
        suffix not recognized.
    """
    if suffix in MARKET_REGISTRY:
        return MARKET_REGISTRY[suffix]
    return None, None, None


def list_supported_suffixes():
    """List all supported exchange suffixes.

    Returns:
        List of suffix strings in priority order (.NS first).
    """
    return _SORTED_SUFFIXES.copy()


def parse_symbol_strict(symbol: str):
    """Parse a symbol strictly, raising on unrecognized format.

    Args:
        symbol: Stock symbol

    Returns:
        (market_code, base_symbol, metadata) tuple.

    Raises:
        ValueError: If symbol is empty or unrecognized.
    """
    if not symbol:
        raise ValueError("Symbol cannot be empty")
    result = parse_symbol(symbol)
    if result[0] is None:
        raise ValueError(f"Unrecognized symbol suffix: {symbol}")
    return result


# Convenience check functions
def is_ns_symbol(symbol: str) -> bool:
    """Check if symbol is an NSE India stock (.NS suffix)."""
    return parse_symbol(symbol)[0] == "in"


def is_jp_symbol(symbol: str) -> bool:
    """Check if symbol is a Japan stock (.T or .JP suffix)."""
    return parse_symbol(symbol)[0] == "jp"


def is_kr_symbol(symbol: str) -> bool:
    """Check if symbol is a Korea stock (.KR or .KS suffix)."""
    return parse_symbol(symbol)[0] == "kr"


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


def get_market_notes(suffix: str) -> str:
    """Get the notes/description for a market suffix.

    Args:
        suffix: Exchange suffix string

    Returns:
        Description string or None if suffix not recognized.
    """
    _, _, notes = get_market_info(suffix)
    return notes
