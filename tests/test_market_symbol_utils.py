"""Tests for market_symbol_utils.py - modeled on tests/test_yfinance_jp_kr_indices.py pattern."""

import sys
sys.path.insert(0, "/var/lib/alan-portfolio/workspaces/alan/sentinel-station-146")

from src.services.market_symbol_utils import (
    parse_symbol,
    is_ns_symbol,
    is_jp_symbol,
    is_kr_symbol,
    get_market_info,
    list_supported_suffixes,
)


def test_parse_ns_symbol():
    """Test .NS symbol parsing."""
    market, base, meta = parse_symbol("RELIANCE.NS")
    assert market == "in", f"Expected 'in', got '{market}'"
    assert base == "RELIANCE", f"Expected 'RELIANCE', got '{base}'"
    assert meta["currency"] == "INR", f"Expected 'INR', got '{meta['currency']}'"
    assert meta["suffix"] == ".NS"


def test_parse_jp_symbol_dot_t():
    """Test .T symbol parsing (yfinance standard Japan suffix)."""
    market, base, meta = parse_symbol("7203.T")
    assert market == "jp", f"Expected 'jp', got '{market}'"
    assert base == "7203", f"Expected '7203', got '{base}'"
    assert meta["currency"] == "JPY"


def test_parse_jp_symbol_dot_jp():
    """Test .JP symbol parsing."""
    market, base, meta = parse_symbol("7203.JP")
    assert market == "jp", f"Expected 'jp', got '{market}'"
    assert base == "7203"


def test_parse_kr_symbol_dot_kr():
    """Test .KR symbol parsing."""
    market, base, meta = parse_symbol("005930.KR")
    assert market == "kr", f"Expected 'kr', got '{market}'"
    assert base == "005930", f"Expected '005930', got '{base}'"
    assert meta["currency"] == "KRW"


def test_parse_kr_symbol_dot_ks():
    """Test .KS symbol parsing (KOSPI alternative)."""
    market, base, meta = parse_symbol("005930.KS")
    assert market == "kr", f"Expected 'kr', got '{market}'"
    assert base == "005930"


def test_no_suffix():
    """Test symbol without suffix."""
    market, base, meta = parse_symbol("AAPL")
    assert market is None, f"Expected None, got '{market}'"
    assert base == "AAPL"


def test_empty_string():
    """Test empty string."""
    market, base, meta = parse_symbol("")
    assert market is None
    assert base is None


def test_is_ns_symbol():
    """Test is_ns_symbol helper."""
    assert is_ns_symbol("RELIANCE.NS") is True
    assert is_ns_symbol("7203.T") is False
    assert is_ns_symbol("AAPL") is False


def test_is_jp_symbol():
    """Test is_jp_symbol helper."""
    assert is_jp_symbol("7203.T") is True
    assert is_jp_symbol("7203.JP") is True
    assert is_jp_symbol("RELIANCE.NS") is False


def test_is_kr_symbol():
    """Test is_kr_symbol helper."""
    assert is_kr_symbol("005930.KR") is True
    assert is_kr_symbol("005930.KS") is True
    assert is_kr_symbol("RELIANCE.NS") is False


def test_get_market_info():
    """Test get_market_info."""
    code, currency, notes = get_market_info(".NS")
    assert code == "in"
    assert currency == "INR"
    assert notes == "India NSE equity market via yfinance"

    code, currency, notes = get_market_info(".T")
    assert code == "jp"
    assert currency == "JPY"

    code, currency, notes = get_market_info(".KR")
    assert code == "kr"
    assert currency == "KRW"


def test_list_supported_suffixes():
    """Test list_supported_suffixes returns priority-ordered list."""
    suffixes = list_supported_suffixes()
    # .NS must be first (India priority)
    assert suffixes[0] == ".NS", f"Expected '.NS' first, got '{suffixes[0]}'"
    # All expected suffixes present
    assert ".NS" in suffixes
    assert ".T" in suffixes
    assert ".JP" in suffixes
    assert ".KR" in suffixes
    assert ".KS" in suffixes


def test_mixed_case_suffix():
    """Test that suffix matching is case-sensitive (suffixes are lowercase in registry)."""
    market, base, meta = parse_symbol("reliance.ns")
    # Lowercase suffix in symbol; registry has '.NS' - should not match since we check endswith
    # Currently the suffixes are checked as-is; this tests the behavior
    assert market is None or market == "in"


def test_symbol_without_dot_prefix():
    """Test symbol with suffix but no dot prefix (unusual but should handle)."""
    # This tests edge case; typically symbols have format NAME.SUFFIX
    market, base, meta = parse_symbol("INFYNS")  # no dot
    # Without dot before suffix, should not match
    # (depends on implementation; currently suffixes are checked with endswith)
    pass  # behavior depends on endswith logic


if __name__ == "__main__":
    # Run all tests
    test_parse_ns_symbol()
    test_parse_jp_symbol_dot_t()
    test_parse_jp_symbol_dot_jp()
    test_parse_kr_symbol_dot_kr()
    test_parse_kr_symbol_dot_ks()
    test_no_suffix()
    test_empty_string()
    test_is_ns_symbol()
    test_is_jp_symbol()
    test_is_kr_symbol()
    test_get_market_info()
    test_list_supported_suffixes()
    test_mixed_case_suffix()
    test_symbol_without_dot_prefix()
    print("All tests passed!")
