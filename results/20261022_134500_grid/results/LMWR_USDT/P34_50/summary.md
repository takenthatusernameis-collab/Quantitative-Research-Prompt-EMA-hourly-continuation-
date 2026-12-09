# EMA Hourly Continuation — LMWR/USDT P34_50

**Symbol:** LMWR/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.2401 |
| net_win_rate | 0.3774 |
| gross_profit_factor | 0.6219 |
| gross_win_rate | 0.4145 |
| sharpe_ratio | -11.5747 |
| sortino_ratio | -5.3373 |
| max_drawdown | 0.9772 |
| cagr | -0.9340 |
| net_avg_win | 14.4078 |
| net_avg_loss | -36.3789 |
| avg_hold_time_bars | 3.3527 |
| exposure | 0.1584 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
