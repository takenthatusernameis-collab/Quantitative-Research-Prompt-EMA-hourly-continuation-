# EMA Hourly Continuation — LMWR/USDT P8_20

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 980 |
| net_profit_factor | 0.3292 |
| net_win_rate | 0.3571 |
| gross_profit_factor | 0.7435 |
| gross_win_rate | 0.3929 |
| sharpe_ratio | -16.4106 |
| sortino_ratio | -9.8754 |
| max_drawdown | 0.9992 |
| cagr | -0.9944 |
| net_avg_win | 14.0088 |
| net_avg_loss | -23.6425 |
| avg_hold_time_bars | 3.1082 |
| exposure | 0.2538 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
