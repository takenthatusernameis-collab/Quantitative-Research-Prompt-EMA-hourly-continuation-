# EMA Hourly Continuation — CAT/USDT P8_50

**Symbol:** CAT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 689 |
| net_profit_factor | 0.4934 |
| net_win_rate | 0.4282 |
| gross_profit_factor | 0.7876 |
| gross_win_rate | 0.4398 |
| sharpe_ratio | -8.1371 |
| sortino_ratio | -4.0791 |
| max_drawdown | 0.9364 |
| cagr | -0.8602 |
| net_avg_win | 30.7845 |
| net_avg_loss | -46.7160 |
| avg_hold_time_bars | 7.2293 |
| exposure | 0.4151 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
