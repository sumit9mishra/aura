# AURA Trade — Backtesting and trader-timemachine

## Keep these modes distinct

1. **Historical replay:** reconstructs events using recorded data in time order.
2. **Backtest:** applies a fixed strategy and fill/cost model to history.
3. **Out-of-sample evaluation:** tests frozen parameters on data not used for fitting or selection.
4. **Walk-forward:** tunes on earlier windows and evaluates the next unseen window repeatedly.
5. **Monte Carlo/bootstrap:** resamples observed trades/returns/blocks to estimate a range of paths. It creates synthetic paths, not new independent market history.

Every result records mode, source/license, date range, strategy version, costs, assumptions, seed, exclusions and reproducibility key. 10,000 draws are 10,000 computational samples from declared history/assumptions, not 10,000 real market sessions or a future guarantee.

## Bias and data controls

- Use a point-in-time universe including delisted securities and historical index membership to reduce survivorship bias.
- Apply splits/dividends/corporate actions as-of date; keep adjusted/unadjusted data distinct.
- Use chronological train/validation/test windows. Never shuffle time; freeze parameters before final holdout.
- A signal at candle close cannot fill at the same close. News uses publication time, not event date alone.
- Detect missing/repeated bars, halts/circuits, zero volume, timezone errors, stale symbols and exchange holidays.
- Candle OHLC cannot show intrabar order. If both stop and target are crossed, disclose ambiguity and use a conservative assumption or higher-resolution permitted data.

## Execution and costs

Model order submit/ack, eligibility, fill, partial fill, cancel, delay, rejected order, gap, spread, market impact and circuit/limit behavior. Include brokerage, STT, exchange transaction fees, GST, SEBI charges and stamp duty using effective-dated rules. Compare gross and net results. Never fill a limit order simply because the candle touched the price; model queue/liquidity uncertainty.

## Statistics

Report sample size/regime coverage, wins/losses, win rate, expectancy/trade, profit factor, average win/loss, max drawdown depth/duration, volatility, exposure, tail loss, risk of ruin under explicit account assumptions, MAE/MFE, probability of target before stop, turnover and costs as a share of gross P&L. Add confidence/distribution ranges where appropriate, parameter sensitivity and regime slices: bull, bear, sideways, volatile, low volume and event-heavy using a disclosed non-peeking rule. Compare against baseline and no-trade.

## Ten-thousand path design

Use block or regime-aware bootstrap where serial dependence and volatility clustering matter; avoid IID single-bar draws as default. Preserve costs/risk controls, seed each run and label synthetic paths. Require enough representative history before drawing conclusions. Ten thousand paths are reasonable for compact arrays on many CPUs; performance/heat on MT6895 is unmeasured. Run large jobs on the development workstation first; use streaming/capped on-device jobs only after safe thermals exist.

## Data-use gate

NSE's published data policy restricts use in virtual-trading/simulation absent the applicable permission. Obtain a dataset agreement that clearly permits local retention, replay, paper simulation and derived metrics before ingesting exchange data. Do not assume broker feeds, website downloads or public datasets permit Time Machine use. [NSE data policy](https://betanseapi.nseindia.com/static/market-data/nse-data-policy) · [NSE history](https://betanseapi.nseindia.com/static/market-data/eod-historical-data-subscription).

## Phase 28A.1.2 prototype status - 10 December 2026

`16_AURA_Trade/aura_trade/engine.py` now implements one-symbol CSV OHLCV validation, lagged signal generation, walk-forward scoring, a capped long-only paper backtest, and deterministic circular block-bootstrap paths. The 19-test host suite runs 10,000 seeded bootstrap paths twice and verifies exact reproducibility. Tests use synthetic data only; no exchange or broker data was imported.

This is an early research model, not a valid Indian-market backtest: the current fee is a simple configurable round-trip basis-point value, and the engine does not yet model effective-dated NSE/BSE taxes/charges, corporate actions, holidays, halts, auction rules, order queues, partial fills, realistic slippage/impact, survivorship bias, or licensed point-in-time data. Do not use its outputs for trading decisions or infer predictive performance from the fixtures. Large bootstrap work stays on the workstation until device thermal safety is proven.
