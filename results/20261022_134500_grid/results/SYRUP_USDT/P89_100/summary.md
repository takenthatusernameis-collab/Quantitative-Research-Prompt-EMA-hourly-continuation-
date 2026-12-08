# EMA Hourly Continuation — SYRUP/USDT P89_100

**Symbol:** SYRUP/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.3130 |
| net_win_rate | 0.4136 |
| gross_profit_factor | 0.8333 |
| gross_win_rate | 0.4678 |
| sharpe_ratio | -7.3722 |
| sortino_ratio | -2.4649 |
| max_drawdown | 0.8173 |
| cagr | -0.7080 |
| net_avg_win | 30.5267 |
| net_avg_loss | -68.7712 |
| avg_hold_time_bars | 2.2508 |
| exposure | 0.0549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
