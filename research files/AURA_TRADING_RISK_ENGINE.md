# AURA Trade — Deterministic Risk and Trade Engine

The risk/trade calculations are inspectable code. AI may explain output but cannot calculate, change or approve an order.

## Entry and exit outputs

`trader-entry` evaluates a versioned rule set: VWAP, RSI, MACD, moving averages, ATR, volume breakouts, support/resistance, trend and relative strength, price action, liquidity and market/sector confirmation. Each candidate stores pass/fail conditions, candidate range, invalidation, data time/version and uncertainty. A score is not a probability of profit unless calibrated and validated.

`trader-exit` returns initial stop, target, risk/reward, trailing rule, partial-profit plan, maximum holding time, gap rule and invalidation. When an OHLC candle crosses both stop and target, mark it ambiguous and use an explicitly conservative fill assumption.

## Position size and controls

Let `E` be current net liquidation equity and `r` the configured risk fraction. Nominal risk budget is `R = E × r`, capped by remaining daily and weekly loss limits. For entry `p`, stop `s`, and estimated per-share costs/slippage `c`, per-share risk is `u = abs(p - s) + c`.

`q = floor(min(R / u, cash_available / p, remaining_symbol_limit / p, remaining_sector_limit / p))`

Reject or flag if quantity is zero; data stale; stop invalid; cost estimate unavailable; risk/reward floor fails; cash/margin insufficient; symbol/sector/correlation exposure fails; open-position/loss-streak limit is reached; or market hours/circuit rules fail. Never increase `r` or `q` to recover losses. Limit edits are user-visible, versioned and audited.

## Costs and portfolio limits

Use effective-dated brokerage, STT, exchange charges, GST, SEBI charges, stamp duty, spread, slippage, liquidity/market impact, partial fills, execution delay, gaps, circuits and order behavior. Values vary by exchange, segment, side, product, broker and effective date. Reconcile with actual contract notes; use the broker's current official calculator/schedule. Missing charges must produce a conservative estimate or block a result, never silently zero.

Portfolio settings include capital, per-trade risk, daily/weekly maximum loss, symbol/sector exposure, correlation ceiling, max open positions, order-size/value caps, cash reserve, margin cap and consecutive-loss lockout. The portfolio risk gate checks paper orders and proposed broker orders independently and records why it accepted, rejected or flagged.

Alerts include entry/stop/target proximity, breakout/volume, earnings/corporate action, invalidation, stale feed, connection loss, risk-limit breach and daily lockout. Each alert shows source/time, rule-set version and status as information, not a guarantee.

## Phase 28A.1.2 early prototype status - 10 December 2026

An initial deterministic paper-only engine now exists at `16_AURA_Trade/aura_trade/engine.py`. It caps risk and notional, enters at the following session's open after a lagged signal, and assumes the stop executes first when both stop and target are touched in one OHLC bar. The host suite tests synthetic walk-forward inputs and reproducible bootstrap behavior.

This does not satisfy full risk-engine validation. Effective-dated Indian fees/taxes, slippage/impact, partial fills, queue position, gaps beyond stop, corporate actions, stale-feed lockouts, portfolio exposures, daily loss locks, and reference-broker reconciliation remain unimplemented. The simple fee-basis-point parameter is not an Indian charges model. No real broker API or order capability is present.

Keep the app as personal research/decision support unless qualified Indian securities counsel reviews its users, personalized entry/exit calls, distribution, remuneration and broker execution. See [SEBI IA overview](https://investor.sebi.gov.in/investment_advisor.html) and [SEBI retail algo framework](https://www.sebi.gov.in/legal/circulars/feb-2025/safer-participation-of-retail-investors-in-algorithmic-trading_91614.html).

Keep the app as personal research/decision support unless qualified Indian securities counsel reviews its users, personalized entry/exit calls, distribution, remuneration and broker execution. See [SEBI IA overview](https://investor.sebi.gov.in/investment_advisor.html) and [SEBI retail algo framework](https://www.sebi.gov.in/legal/circulars/feb-2025/safer-participation-of-retail-investors-in-algorithmic-trading_91614.html).
