# EMA Hourly Continuation — ORAI/USDT P50_100

**Symbol:** ORAI/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.6486 |
| net_win_rate | 0.4674 |
| gross_profit_factor | 0.9177 |
| gross_win_rate | 0.4703 |
| sharpe_ratio | -3.6176 |
| sortino_ratio | -1.3086 |
| max_drawdown | 0.5799 |
| cagr | -0.4539 |
| net_avg_win | 63.0286 |
| net_avg_loss | -85.2849 |
| avg_hold_time_bars | 6.3484 |
| exposure | 0.1867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
