# EMA Hourly Continuation — KAIA/USDT P20_26

**Symbol:** KAIA/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 676 |
| net_profit_factor | 0.2059 |
| net_win_rate | 0.3595 |
| gross_profit_factor | 0.8478 |
| gross_win_rate | 0.4423 |
| sharpe_ratio | -15.3055 |
| sortino_ratio | -7.9180 |
| max_drawdown | 0.9973 |
| cagr | -0.9859 |
| net_avg_win | 10.6390 |
| net_avg_loss | -29.0010 |
| avg_hold_time_bars | 2.2263 |
| exposure | 0.1244 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
