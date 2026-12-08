# EMA Hourly Continuation — MBL/USDT P50_55

**Symbol:** MBL/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 477 |
| net_profit_factor | 0.0814 |
| net_win_rate | 0.2453 |
| gross_profit_factor | 0.4734 |
| gross_win_rate | 0.3145 |
| sharpe_ratio | -16.1227 |
| sortino_ratio | -7.3055 |
| max_drawdown | 0.9963 |
| cagr | -0.9826 |
| net_avg_win | 7.5410 |
| net_avg_loss | -30.1251 |
| avg_hold_time_bars | 5.2348 |
| exposure | 0.2064 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
