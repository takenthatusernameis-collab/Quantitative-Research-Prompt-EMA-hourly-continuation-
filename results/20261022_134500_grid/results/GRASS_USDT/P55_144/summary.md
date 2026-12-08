# EMA Hourly Continuation — GRASS/USDT P55_144

**Symbol:** GRASS/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.5906 |
| net_win_rate | 0.4569 |
| gross_profit_factor | 0.8474 |
| gross_win_rate | 0.4601 |
| sharpe_ratio | -3.7837 |
| sortino_ratio | -1.2676 |
| max_drawdown | 0.5680 |
| cagr | -0.4550 |
| net_avg_win | 56.9584 |
| net_avg_loss | -81.1197 |
| avg_hold_time_bars | 10.0415 |
| exposure | 0.2619 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
