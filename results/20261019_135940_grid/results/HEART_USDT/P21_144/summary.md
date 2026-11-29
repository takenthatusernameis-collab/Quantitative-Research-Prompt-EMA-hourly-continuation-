# EMA Hourly Continuation — HEART/USDT P21_144

**Symbol:** HEART/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 429 |
| net_profit_factor | 0.5784 |
| net_win_rate | 0.4429 |
| gross_profit_factor | 0.8141 |
| gross_win_rate | 0.4545 |
| sharpe_ratio | -3.3453 |
| sortino_ratio | -0.9683 |
| max_drawdown | 0.7127 |
| cagr | -0.3744 |
| net_avg_win | 49.9635 |
| net_avg_loss | -68.6778 |
| avg_hold_time_bars | 25.9790 |
| exposure | 0.5066 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
