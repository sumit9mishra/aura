# AURA Trade — Optional Broker Integration

Broker integration is a later optional adapter. Paper trading is the default and only development mode. No broker credentials or live order calls are configured.

## Separate modes

- **Paper:** local ledger/simulated fills; no broker credentials and no order endpoint reachable.
- **Broker-linked read-only:** approved quotes/account/position access; no order-placement capability in this process.
- **Live order-capable:** separate service, activated only after user setup, broker onboarding, compliance review and explicit approval for each order.

The UI shows persistent PAPER/LIVE status. Global kill switch blocks new submissions and cancels eligible pending orders if supported. Each order intent records user confirmation, data time, risk/strategy version, quantity, price type and outcome. Use idempotency keys, duplicate detection, order/trade reconciliation, connection monitoring and safe timeout/retry handling.

## Zerodha Kite Connect candidate

Kite Connect documents REST quotes, instruments, historical candles, portfolios and orders plus WebSocket quote/order updates. As checked 8 Dec 2026, Personal is free without live/history data; Connect is ₹500/app/month with live WebSockets and historical candles. Official documentation lists quote 1 request/s, history 3/s and order placement 10/s plus other account limits. Re-check plan/terms when implementing.

Kite requires an active account and 2FA/TOTP. Its docs state mobile/desktop apps need a remote backend for the login handshake and must never embed `api_secret` in the client. Keep secrets in a protected broker service/vault, out of app logs, AI prompts and source. Use scoped/short-lived tokens; revoke on disconnect.

Sources: [Kite overview/authentication](https://kite.trade/docs/connect/v3/), [WebSocket](https://kite.trade/docs/connect/v3/websocket/), [rate limits](https://kite.trade/docs/connect/v3/exceptions/), [official pricing](https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/what-are-the-charges-for-kite-apis).

## Regulatory and operational gate

SEBI's retail algo/API framework (4 Feb 2025 circular and later implementation dates) allocates duties to brokers/algo providers and calls for controls, monitoring and traceability. Current broker implementation, registration thresholds and IP/API requirements must be verified for the chosen arrangement; do not hard-code a presumed exemption. [SEBI circular](https://www.sebi.gov.in/legal/circulars/feb-2025/safer-participation-of-retail-investors-in-algorithmic-trading_91614.html).

Before order capability: confirm broker permission and API terms; review current SEBI/exchange rules with qualified counsel; validate paper mode, failure handling and reconciliation; set max value/quantity, daily loss, duplicate, market-hours and stale-data gates; require per-order user approval; maintain protected audit events; verify kill-switch behavior. Never bypass broker authentication, rate limits, static-IP controls or exchange restrictions. No real order is placed during development.
