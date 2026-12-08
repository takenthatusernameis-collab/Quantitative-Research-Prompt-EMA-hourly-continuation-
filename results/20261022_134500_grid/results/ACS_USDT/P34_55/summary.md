# EMA Hourly Continuation — ACS/USDT P34_55

**Symbol:** ACS/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.2243 |
| net_win_rate | 0.2967 |
| gross_profit_factor | 0.5224 |
| gross_win_rate | 0.3311 |
| sharpe_ratio | -14.8345 |
| sortino_ratio | -7.1351 |
| max_drawdown | 0.9940 |
| cagr | -0.9750 |
| net_avg_win | 15.8784 |
| net_avg_loss | -29.8664 |
| avg_hold_time_bars | 4.8279 |
| exposure | 0.2434 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
