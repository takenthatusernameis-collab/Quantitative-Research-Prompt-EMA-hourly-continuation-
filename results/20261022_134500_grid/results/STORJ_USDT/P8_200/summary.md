# EMA Hourly Continuation — STORJ/USDT P8_200

**Symbol:** STORJ/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 265 |
| net_profit_factor | 0.5569 |
| net_win_rate | 0.4377 |
| gross_profit_factor | 0.8008 |
| gross_win_rate | 0.4453 |
| sharpe_ratio | -3.9138 |
| sortino_ratio | -1.2122 |
| max_drawdown | 0.5701 |
| cagr | -0.4376 |
| net_avg_win | 59.0912 |
| net_avg_loss | -82.6095 |
| avg_hold_time_bars | 33.6755 |
| exposure | 0.7437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
