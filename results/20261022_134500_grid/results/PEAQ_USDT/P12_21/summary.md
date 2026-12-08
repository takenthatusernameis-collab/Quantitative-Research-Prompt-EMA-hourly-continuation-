# EMA Hourly Continuation — PEAQ/USDT P12_21

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 744 |
| net_profit_factor | 0.4448 |
| net_win_rate | 0.4395 |
| gross_profit_factor | 0.9021 |
| gross_win_rate | 0.4637 |
| sharpe_ratio | -9.9635 |
| sortino_ratio | -5.1768 |
| max_drawdown | 0.9736 |
| cagr | -0.9258 |
| net_avg_win | 23.8087 |
| net_avg_loss | -41.9704 |
| avg_hold_time_bars | 2.8696 |
| exposure | 0.1779 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
