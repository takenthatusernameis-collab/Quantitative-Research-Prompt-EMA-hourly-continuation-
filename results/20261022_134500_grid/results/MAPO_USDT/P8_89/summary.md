# EMA Hourly Continuation — MAPO/USDT P8_89

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.3059 |
| net_win_rate | 0.3478 |
| gross_profit_factor | 0.6875 |
| gross_win_rate | 0.3732 |
| sharpe_ratio | -8.3991 |
| sortino_ratio | -2.6946 |
| max_drawdown | 0.8595 |
| cagr | -0.7528 |
| net_avg_win | 39.1362 |
| net_avg_loss | -68.2351 |
| avg_hold_time_bars | 31.5833 |
| exposure | 0.7264 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
