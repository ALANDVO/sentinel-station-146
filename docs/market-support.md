# Market Support

## Overview
This document describes the market exchange support in sentinel-station-146, an LLM-powered multi-market stock analysis system.

## Supported Markets

### India (NSE) - `.NS` suffix
- **Market code**: `in`
- **Currency**: INR (Indian Rupee)
- **Exchange**: National Stock Exchange of India
- **Trading hours**: 09:15 - 15:30 IST (Asia/Kolkata)
- **Suffix recognition**: `.NS`
- **Example symbols**: RELIANCE.NS, INFY.NS, TCS.NS

### Japan - `.T`/`.JP` suffix
- **Market code**: `jp`
- **Currency**: JPY (Japanese Yen)
- **Exchange**: Tokyo Stock Exchange
- **Trading hours**: 09:00 - 15:00 JST (Asia/Tokyo)
- **Suffix recognition**: `.T` (yfinance standard), `.JP`
- **Example symbols**: 7203.T (Toyota), 9984.T (SoftBank), 6758.JP (Fanuc)

### Korea - `.KR`/`.KS` suffix
- **Market code**: `kr`
- **Currency**: KRW (South Korean Won)
- **Exchange**: KOSPI/KOSDAQ
- **Trading hours**: 09:00 - 15:00 KST (Asia/Seoul)
- **Suffix recognition**: `.KR` (KOSPI), `.KS` (alternative)
- **Example symbols**: 005930.KR (Samsung Electronics), 035420.KR (Naver)

## Suffix Priority
When parsing symbols, suffixes are checked in the following priority order:
1. `.NS` (India) - highest priority
2. `.T` (Japan, yfinance standard)
3. `.JP` (Japan)
4. `.KR` (Korea, KOSPI)
5. `.KS` (Korea, alternative)

This ensures `.NS` is always matched first, avoiding collisions with other suffixes of the same length.

## Indices / Market Review
- **NIFTY 50** (`^NSEI`): Broad market index for India, included in cross-asset context
- **SENSEX** (`^BSESN`): Broad market index for India, included in cross-asset context

## Unrecognized Symbols
Symbols without a recognized suffix are treated as unmarked:
- `parse_symbol("AAPL")` returns `(None, "AAPL", {})`
- `is_ns_symbol("AAPL")` returns `False`
- Market code defaults to `"unknown"` in routing functions

## Yfinance Data Routing
The `yfinance_fetcher` module routes data requests through yfinance with market awareness:
- Recognized suffixes attach `market` and `currency` metadata to results
- Unrecognized symbols proceed without market-specific metadata
- Currency conversion is not performed; data is returned in the market's native currency

## Limitations (MVP)
- BSE (`.BO`) support: Not included in this MVP; yfinance reliability for .BO is poor
- India holiday calendar: XBOM holidays available through 2026 only; full calendar to be added
- Market fundamentals: India-specific fundamentals (P/B, face value, etc.) not yet supported
- Options/F&O: Option chain data not supported for any market in this release

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
