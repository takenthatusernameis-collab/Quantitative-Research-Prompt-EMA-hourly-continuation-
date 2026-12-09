# EMA Hourly Continuation — DENT/USDT P34_100

**Symbol:** DENT/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 550 |
| net_profit_factor | 0.4330 |
| net_win_rate | 0.3673 |
| gross_profit_factor | 0.6642 |
| gross_win_rate | 0.3709 |
| sharpe_ratio | -9.0701 |
| sortino_ratio | -4.0287 |
| max_drawdown | 0.9352 |
| cagr | -0.8616 |
| net_avg_win | 35.2836 |
| net_avg_loss | -47.3019 |
| avg_hold_time_bars | 6.7764 |
| exposure | 0.3106 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
