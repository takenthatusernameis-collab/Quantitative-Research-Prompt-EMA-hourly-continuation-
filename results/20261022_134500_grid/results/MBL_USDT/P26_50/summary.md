# EMA Hourly Continuation — MBL/USDT P26_50

**Symbol:** MBL/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 559 |
| net_profit_factor | 0.1463 |
| net_win_rate | 0.3095 |
| gross_profit_factor | 0.4411 |
| gross_win_rate | 0.3453 |
| sharpe_ratio | -13.9573 |
| sortino_ratio | -6.4976 |
| max_drawdown | 0.9898 |
| cagr | -0.9637 |
| net_avg_win | 9.8066 |
| net_avg_loss | -30.0360 |
| avg_hold_time_bars | 6.0304 |
| exposure | 0.2786 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
