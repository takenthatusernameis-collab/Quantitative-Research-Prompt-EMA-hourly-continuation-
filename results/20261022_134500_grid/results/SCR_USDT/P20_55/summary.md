# EMA Hourly Continuation — SCR/USDT P20_55

**Symbol:** SCR/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 522 |
| net_profit_factor | 0.5435 |
| net_win_rate | 0.4770 |
| gross_profit_factor | 0.9838 |
| gross_win_rate | 0.4943 |
| sharpe_ratio | -5.8778 |
| sortino_ratio | -2.5612 |
| max_drawdown | 0.8296 |
| cagr | -0.7116 |
| net_avg_win | 39.1017 |
| net_avg_loss | -65.6225 |
| avg_hold_time_bars | 5.3008 |
| exposure | 0.2306 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
