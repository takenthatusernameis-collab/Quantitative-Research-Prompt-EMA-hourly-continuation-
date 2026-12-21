# EMA Hourly Continuation — HEART/USDT P21_50

**Symbol:** HEART/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 745 |
| net_profit_factor | 0.4567 |
| net_win_rate | 0.4148 |
| gross_profit_factor | 0.7475 |
| gross_win_rate | 0.4255 |
| sharpe_ratio | -7.1437 |
| sortino_ratio | -2.7254 |
| max_drawdown | 0.9700 |
| cagr | -0.7489 |
| net_avg_win | 26.3561 |
| net_avg_loss | -40.9016 |
| avg_hold_time_bars | 6.1450 |
| exposure | 0.2081 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
