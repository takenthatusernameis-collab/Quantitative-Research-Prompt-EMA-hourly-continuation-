# EMA Hourly Continuation — AGI/USDT P34_50

**Symbol:** AGI/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.3406 |
| net_win_rate | 0.4094 |
| gross_profit_factor | 0.8386 |
| gross_win_rate | 0.4392 |
| sharpe_ratio | -8.2707 |
| sortino_ratio | -3.1858 |
| max_drawdown | 0.8877 |
| cagr | -0.7973 |
| net_avg_win | 27.7853 |
| net_avg_loss | -56.5605 |
| avg_hold_time_bars | 4.1067 |
| exposure | 0.1379 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
