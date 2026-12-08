# EMA Hourly Continuation — CCD/USDT P20_100

**Symbol:** CCD/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 587 |
| net_profit_factor | 0.5019 |
| net_win_rate | 0.4514 |
| gross_profit_factor | 0.9010 |
| gross_win_rate | 0.4685 |
| sharpe_ratio | -4.4777 |
| sortino_ratio | -1.5004 |
| max_drawdown | 0.8532 |
| cagr | -0.5244 |
| net_avg_win | 32.1917 |
| net_avg_loss | -52.7856 |
| avg_hold_time_bars | 14.9267 |
| exposure | 0.3965 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
