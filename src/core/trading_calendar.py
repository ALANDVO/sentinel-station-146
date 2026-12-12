"""Trading calendar for multi-market support.

Defines MARKET_EXCHANGE entries and session schedules for supported markets.
Currently implements India (NSE) with Asia/Kolkata timezone.
"""

from datetime import time

# Market exchange definitions: market_code -> exchange config
MARKET_EXCHANGE = {
    # Japan
    "jp": {
        "name": "Tokyo Stock Exchange",
        "timezone": "Asia/Tokyo",
        "session": time(9, 0),  # 9:00 AM JST
        "close": time(15, 0),  # 3:00 PM JST
        "holidays": None,  # Placeholder; populated from JP holiday calendar
    },
    # Korea
    "kr": {
        "name": "KOSPI/KOSDAQ",
        "timezone": "Asia/Seoul",
        "session": time(9, 0),
        "close": time(15, 0),
        "holidays": None,
    },
    # India
    "in": {
        "name": "National Stock Exchange of India",
        "timezone": "Asia/Kolkata",
        "session": time(9, 15),  # 9:15 AM IST
        "close": time(15, 30),  # 3:30 PM IST
        "holidays": None,  # Will be populated; XBOM holidays through 2026 only
    },
}

# Session schedule: market_code -> (open, close) time objects
SESSION_SCHEDULE = {
    "jp": (time(9, 0), time(15, 0)),
    "kr": (time(9, 0), time(15, 0)),
    "in": (time(9, 15), time(15, 30)),
}


def get_exchange_info(market_code: str) -> dict:
    """Get exchange configuration for a market code.

    Args:
        market_code: Market code string (e.g., 'in', 'jp', 'kr')

    Returns:
        Dict with exchange config or empty dict if unknown.
    """
    return MARKET_EXCHANGE.get(market_code, {})


def get_session_times(market_code: str) -> tuple:
    """Get trading session open/close times for a market.

    Args:
        market_code: Market code string

    Returns:
        Tuple of (open_time, close_time) or (None, None) if unknown.
    """
    return SESSION_SCHEDULE.get(market_code, (None, None))


def is_market_open(market_code: str = None) -> bool:
    """Check if a market is currently open.

    Note: This is a skeleton; real implementation would check current time
    against the market's session schedule and holiday calendar.

    Args:
        market_code: Optional market code; if None, checks all markets

    Returns:
        True if the market is currently in session.
    """
    # Skeleton: always returns False until full timezone/holiday logic is added
    return False


def list_supported_markets() -> list:
    """List all supported market codes.

    Returns:
        List of market code strings.
    """
    return list(MARKET_EXCHANGE.keys())


# Convenience for India
def get_india_exchange() -> dict:
    """Get India NSE exchange configuration."""
    return MARKET_EXCHANGE.get("in", {})


def get_india_session() -> tuple:
    """Get India NSE trading session times."""
    return SESSION_SCHEDULE.get("in", (None, None))
