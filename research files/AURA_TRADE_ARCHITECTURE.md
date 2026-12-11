# AURA Trade — Application and Service Architecture

**Status:** design; no production app, market-data connector, broker integration or order engine exists. Paper-only development.  
**Detailed requirements:** [Trade architecture](AURA_TRADING_ARCHITECTURE.md), [risk engine](AURA_TRADING_RISK_ENGINE.md), [Time Machine/backtesting](AURA_BACKTESTING_AND_TIMEMACHINE.md), [market-data sources and licensing](AURA_INDIAN_MARKET_DATA_SOURCES.md).

## Independent app boundary

AURA Trade is an independently launched application with its own icon, package identity, UI, settings, permission grants, process, database, local key material and audit history. Provisional package name com.aura.trade is not finalized. It shares only versioned OS services and a narrow authenticated AURA AI explanation API. It has no access to HackLab data or permissions.

Its data flow is: Trade UI → typed Trade API → market-data adapters → quality, freshness and entitlement checks → Trade-owned store → deterministic indicators and strategy engine → independent risk gate → paper ledger/simulator. Replay and backtests use the owned store under data-license rules. A scoped AI explanation API returns read-only explanations; risk decisions and paper state are audited.

The AI is read-only over selected, already-computed outputs. It can explain an entry/exit plan and expose data timestamps, assumptions, uncertainty and source links. It cannot calculate the authoritative risk amount, change risk settings, write positions or submit/modify orders. All calculations and the final risk decision belong to deterministic code.

## Data plane

Adapters produce a canonical event with exchange, instrument identifier, value units, source/provider, event and receive timestamps, timezone, data mode (live/delayed/historical/simulated), entitlement/license, corporate-action basis and quality flags. Normalize timestamps to UTC; render market time in Asia/Kolkata. Preserve source data only to the extent the agreement permits. Reject stale, duplicated, out-of-order, missing or incorrectly adjusted input before analysis; visibly indicate delay and feed loss.

Use an app-private SQLite database for settings, watchlists, alerts, paper ledger and audit metadata; use a bounded local candle cache. Larger research data can remain on a development workstation in a format and location allowed by its license. Do not silently sync to a shared HackLab store. A PostgreSQL service is unnecessary for the initial single-user handset.

## User modules

- Market overview, NSE/BSE watchlists, instrument search, chart/history, news and corporate announcements.
- trader-entry creates a candidate and records the exact rules, input snapshot, data time and invalidation.
- trader-exit declares stop, target, trail/time stop, partial exits and conservative gap/ambiguous-bar handling.
- trader-risk computes position size after cost, liquidity, concentration, correlation and loss-limit checks.
- trader-budget exposes available cash, reserves, exposure and configured limits; it cannot increase risk after losses.
- trader-alerts surfaces stale feeds, plan conditions, corporate events, connectivity and risk lockouts.
- trader-timemachine performs replay, backtest, walk-forward and seeded resampling with explicit synthetic-path labeling.
- Portfolio, paper journal and risk dashboards present exposure and drawdown assumptions.

All screens show source, timestamp, data mode and freshness. Paper mode is persistent and visually unmistakable. No live broker integration is enabled during development.

## Paper execution and evaluation

The paper broker is an internal deterministic state machine: proposal → risk decision → simulated submit/ack → fill/partial/reject/cancel → ledger reconciliation. A fill model includes delay, spread, charges, slippage, gaps, circuit limits and liquidity assumptions. A candle touching a limit does not prove a fill; if OHLC crosses both stop and target, mark the path ambiguous and apply the declared conservative model.

Backtests must avoid look-ahead and survivorship leakage, use point-in-time universe and corporate actions, chronological splits, frozen holdout parameters, explicit costs and a no-trade/baseline comparison. A 10,000-run bootstrap is 10,000 simulated draws from assumptions and historical samples; it is not 10,000 new observations or evidence of future returns. Data rights for storage, replay and virtual trading must be confirmed before ingesting exchange data.

## Optional broker boundary

Later authorized broker integration must be a separate adapter with provider authentication, read-only portfolio mode, order preview, independent deterministic risk approval, per-order user confirmation, idempotency, status reconciliation, rate limits, audit and kill switch. Live order access stays disabled unless separate product, legal, provider and security reviews pass. The model never receives broker credentials and cannot directly call an order endpoint. No real orders are used in development.

## Implementation gates

1. Confirm lawful data source and permitted use.
2. Implement canonical schema and fixture-based validation.
3. Implement deterministic fee/risk/paper-ledger core and property tests.
4. Verify replay and walk-forward against known fixtures with no look-ahead.
5. Add app-private storage, UI, audit and stale-data UX.
6. Review AI read-only API and app isolation.
7. Only after stable native OS and explicit approvals, consider a broker adapter.

Native Linux has not booted on the handset, so this design is not a claim that on-device UI or hardware integration is available.
