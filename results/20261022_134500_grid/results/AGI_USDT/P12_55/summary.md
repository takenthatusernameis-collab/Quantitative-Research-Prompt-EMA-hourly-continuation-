# EMA Hourly Continuation — AGI/USDT P12_55

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.5464 |
| net_win_rate | 0.4515 |
| gross_profit_factor | 0.8936 |
| gross_win_rate | 0.4660 |
| sharpe_ratio | -5.1029 |
| sortino_ratio | -1.9809 |
| max_drawdown | 0.7321 |
| cagr | -0.6097 |
| net_avg_win | 46.9189 |
| net_avg_loss | -70.6672 |
| avg_hold_time_bars | 13.1505 |
| exposure | 0.4515 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
