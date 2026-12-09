# EMA Hourly Continuation — SCR/USDT P8_55

**Symbol:** SCR/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 526 |
| net_profit_factor | 0.5662 |
| net_win_rate | 0.4829 |
| gross_profit_factor | 0.9660 |
| gross_win_rate | 0.4943 |
| sharpe_ratio | -5.4066 |
| sortino_ratio | -2.3485 |
| max_drawdown | 0.8178 |
| cagr | -0.6861 |
| net_avg_win | 40.8834 |
| net_avg_loss | -67.4243 |
| avg_hold_time_bars | 11.6483 |
| exposure | 0.5106 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
