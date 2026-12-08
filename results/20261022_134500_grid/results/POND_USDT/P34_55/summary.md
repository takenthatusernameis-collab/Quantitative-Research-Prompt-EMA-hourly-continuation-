# EMA Hourly Continuation — POND/USDT P34_55

**Symbol:** POND/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 561 |
| net_profit_factor | 0.2773 |
| net_win_rate | 0.3316 |
| gross_profit_factor | 0.6328 |
| gross_win_rate | 0.3494 |
| sharpe_ratio | -12.0021 |
| sortino_ratio | -5.4913 |
| max_drawdown | 0.9761 |
| cagr | -0.9334 |
| net_avg_win | 20.1273 |
| net_avg_loss | -35.9978 |
| avg_hold_time_bars | 3.6239 |
| exposure | 0.1694 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
