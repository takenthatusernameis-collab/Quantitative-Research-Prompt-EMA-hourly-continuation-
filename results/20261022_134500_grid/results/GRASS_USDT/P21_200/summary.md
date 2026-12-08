# EMA Hourly Continuation — GRASS/USDT P21_200

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 250 |
| net_profit_factor | 0.5659 |
| net_win_rate | 0.4400 |
| gross_profit_factor | 0.7722 |
| gross_win_rate | 0.4480 |
| sharpe_ratio | -3.3909 |
| sortino_ratio | -1.0239 |
| max_drawdown | 0.4950 |
| cagr | -0.3778 |
| net_avg_win | 56.6406 |
| net_avg_loss | -78.6375 |
| avg_hold_time_bars | 29.4480 |
| exposure | 0.6135 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
