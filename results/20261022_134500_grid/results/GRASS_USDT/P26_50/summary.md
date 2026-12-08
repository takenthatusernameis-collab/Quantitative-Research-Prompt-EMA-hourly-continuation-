# EMA Hourly Continuation — GRASS/USDT P26_50

**Symbol:** GRASS/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 563 |
| net_profit_factor | 0.5353 |
| net_win_rate | 0.4636 |
| gross_profit_factor | 0.9822 |
| gross_win_rate | 0.4831 |
| sharpe_ratio | -6.4036 |
| sortino_ratio | -2.8979 |
| max_drawdown | 0.8552 |
| cagr | -0.7529 |
| net_avg_win | 37.6279 |
| net_avg_loss | -60.7515 |
| avg_hold_time_bars | 3.7336 |
| exposure | 0.1752 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
