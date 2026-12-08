# EMA Hourly Continuation — CCD/USDT P50_100

**Symbol:** CCD/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 502 |
| net_profit_factor | 0.3345 |
| net_win_rate | 0.3865 |
| gross_profit_factor | 0.7254 |
| gross_win_rate | 0.4044 |
| sharpe_ratio | -6.6004 |
| sortino_ratio | -2.0716 |
| max_drawdown | 0.9304 |
| cagr | -0.6485 |
| net_avg_win | 24.0550 |
| net_avg_loss | -45.2956 |
| avg_hold_time_bars | 7.5677 |
| exposure | 0.1719 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
