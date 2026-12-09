# EMA Hourly Continuation — LMWR/USDT P34_55

**Symbol:** LMWR/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 553 |
| net_profit_factor | 0.2423 |
| net_win_rate | 0.3888 |
| gross_profit_factor | 0.6207 |
| gross_win_rate | 0.4159 |
| sharpe_ratio | -10.9815 |
| sortino_ratio | -4.9773 |
| max_drawdown | 0.9691 |
| cagr | -0.9191 |
| net_avg_win | 14.4021 |
| net_avg_loss | -37.8021 |
| avg_hold_time_bars | 3.8608 |
| exposure | 0.1779 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
