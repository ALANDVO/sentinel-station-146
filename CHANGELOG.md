# Changelog

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [Unreleased]

### Added
- NIFTY 50 (`^NSEI`) and SENSEX (`^BSESN`) index support via yfinance
- `src/fetchers/yfinance_fetcher.py` attaches `nifty_50` and `sensex` metadata for .NS symbols
- `docs/market-support.md` documents India NSE index coverage

### Modified
- Repository bootstrap from empty checkout
- `src/services/market_symbol_utils.py` with `parse_symbol()`, `is_ns_symbol()`, `is_jp_symbol()`, `is_kr_symbol()`
- `src/services/stock_code_utils.py` with code normalization and validation
- `src/core/trading_calendar.py` with India NSE trading session (9:15-15:30 IST, Asia/Kolkata)
- `src/fetchers/yfinance_fetcher.py` with market-aware yfinance data routing
- `tests/test_market_symbol_utils.py` with 14 tests modelled on `tests/test_yfinance_jp_kr_indices.py` pattern
- `feature-plan.json` with Indian market feature roadmap
- `PLAN.md` with implementation roadmap

### Modified
- Repository bootstrap from empty checkout

## [Future] - Planned
- trading_calendar: Full India holiday calendar integration
- indices_mapping: NIFTY 50 and SENSEX index support
- prompt_semantics: Indian-market prompt wording updates
- offline_tests_docs: Expanded test suite and documentation

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
