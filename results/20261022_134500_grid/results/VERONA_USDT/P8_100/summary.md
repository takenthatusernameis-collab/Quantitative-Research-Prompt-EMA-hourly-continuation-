# EMA Hourly Continuation — VERONA/USDT P8_100

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.5150 |
| net_win_rate | 0.4278 |
| gross_profit_factor | 0.7908 |
| gross_win_rate | 0.4357 |
| sharpe_ratio | -5.4024 |
| sortino_ratio | -2.0006 |
| max_drawdown | 0.7355 |
| cagr | -0.6172 |
| net_avg_win | 47.6600 |
| net_avg_loss | -69.1933 |
| avg_hold_time_bars | 17.1234 |
| exposure | 0.5437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
