# EMA Hourly Continuation — DAO/USDT P26_50

**Symbol:** DAO/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 742 |
| net_profit_factor | 0.1777 |
| net_win_rate | 0.2547 |
| gross_profit_factor | 0.3700 |
| gross_win_rate | 0.2803 |
| sharpe_ratio | -17.7011 |
| sortino_ratio | -9.4909 |
| max_drawdown | 0.9988 |
| cagr | -0.9924 |
| net_avg_win | 11.4196 |
| net_avg_loss | -21.9636 |
| avg_hold_time_bars | 3.7574 |
| exposure | 0.2323 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
