# AURA Trade — System Architecture

**Purpose:** Independent Indian-market research, risk and paper-trading app. It is separate from AURA HackLab in UI, process, package, settings, grants and database.

## Component layout

```mermaid
flowchart LR
  UI[AURA Trade UI] --> API[Trade app API]
  API --> MD[Market data adapters]
  MD --> N[Normalizer and quality checks]
  N --> DB[(Trade-owned SQLite / Parquet)]
  DB --> IND[Deterministic indicators]
  IND --> STR[trader-entry / trader-exit]
  STR --> RISK[trader-risk / trader-budget]
  RISK --> ALERT[trader-alerts]
  RISK --> PAPER[Paper broker and journal]
  DB --> TM[trader-timemachine]
  TM --> PAPER
  API --> AI[AURA AI: scoped explanation API]
  BROKER[Optional authorized broker service] --> MD
  PAPER -. default; no live credentials .-> UI
```

The AI connection is read-only for prices, calculations, reports and portfolio summaries. Deterministic code owns calculations; the model can explain returned data with source/time and uncertainty. It cannot write the journal, change risk limits or send an order.

## App boundary and storage

- Provisional package ID `com.aura.trade`; own icon, launcher, UI, settings and update package.
- Separate private SQLite database for account settings, trades, alerts, strategies, paper portfolio and audit journal; never share database files with HackLab.
- Common OS integration is through the OS session service, notification service, keyring and a narrow AURA AI socket/API. No shared app process or unrestricted filesystem access.
- Every normalized record retains provider, exchange, instrument, timestamp/timezone, delay/entitlement, adjustment status and provenance.

## Services and technology

| Area | Proposed baseline | Reason / limit |
|---|---|---|
| Touch UI | Qt/QML candidate for charts/forms; final choice waits for the target mobile shell | Native Linux display is not running on the phone |
| Deterministic API | Rust library or unprivileged local service with typed interfaces | Memory-safe core; no OS privilege |
| Research | Python batch jobs/notebooks on development workstation | Strong analytics ecosystem; production results still come from deterministic engine |
| On-device data | SQLite for app state and bounded candle cache; Parquet for licensed research history on host storage | Simple single-user state plus bulk analytics |
| Server | PostgreSQL only if multi-device or hosted multi-user features are needed | Adds operations/network/secret-management burden |

No full app implementation should start before native Linux boot feasibility and the target shell are resolved.

## Mobile navigation and user-facing features

Keep the core screens usable without a live feed: Market overview (NSE/BSE indices such as Nifty 50, Bank Nifty and Sensex when covered by the provider), Watchlists, Instrument search, Instrument detail, Charts, News and corporate announcements, Entry/exit plan, Alerts, Paper portfolio, Trade journal, Risk/budget dashboard, Time Machine, and Settings/Broker connection. The instrument page combines timestamped price/history with technical indicators and links to the original announcement or news source. Coverage depends on the selected provider and exchange entitlement.

Every quote, chart and replay screen shows its exchange/provider, data mode (live, delayed, historical, simulated) and freshness. Paper mode is visibly persistent across the app. The live broker connection remains a separate, disabled-by-default setting and cannot silently change the order destination.

## Functional modules

- `trader-entry`: configured setup conditions, candidate price range, invalidation, data age and explanation.
- `trader-exit`: initial stop, target, trailing rule, time stop, gap/ambiguous-bar handling and partial exit plan.
- `trader-risk`: maximum loss, sizing, concentration/correlation, open positions and loss-streak checks.
- `trader-budget`: capital, cash and margin; never increase sizing to recover losses.
- `trader-alerts`: local conditions plus stale data, events and connection/risk warnings.
- `trader-timemachine`: replay, walk-forward, out-of-sample and resampling.
- `trader-broker`: paper adapter initially; authorized live adapter later behind approval/risk gates.

## Data integrity and order of work

Store raw source values beside normalized values where the agreement allows. Use exchange+tradingsymbol and effective-dated identifiers rather than assuming broker token IDs never recycle. Store timestamps in UTC and display `Asia/Kolkata`. Label live, delayed, historical, simulated and stale data separately. Corporate actions, point-in-time universes, trading calendars and halts must be explicit.

Implementation order: provider contract and canonical schema; one licensed historical source; data validation; indicators/risk; paper ledger; strategy/alert UI; Time Machine; then live feed and optional broker. The current blocker is data entitlement: direct real-time exchange feeds are paid/licensed, and NSE policy restricts data use in virtual-trading/simulation without appropriate permission. See [market data sources](AURA_INDIAN_MARKET_DATA_SOURCES.md).

## Phase 28A.1.2 offline prototype - 10 December 2026

Source: `16_AURA_Trade/aura_trade/engine.py`. The current host-only engine validates one-symbol OHLCV CSVs, emits strictly lagged moving-average signals, performs walk-forward scoring, runs a capped long-only paper simulation with conservative stop-first intrabar ordering, and supports a seeded circular block bootstrap (including 10,000-run execution). Core integration exposes only a fixed-parameter paper backtest under an app-scoped grant. Trade has its own package ID, data path, SVG icon, and desktop-entry stub.

No NSE/BSE feed, licensed market history, Git data repository, native graphical UI, portfolio service, broker API, or real-order operation is implemented. Synthetic test series are not market evidence. Verify dataset rights before importing exchange or broker history.
