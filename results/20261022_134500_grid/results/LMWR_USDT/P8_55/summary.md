# EMA Hourly Continuation — LMWR/USDT P8_55

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 671 |
| net_profit_factor | 0.4599 |
| net_win_rate | 0.4158 |
| gross_profit_factor | 0.7955 |
| gross_win_rate | 0.4203 |
| sharpe_ratio | -9.1514 |
| sortino_ratio | -4.5081 |
| max_drawdown | 0.9548 |
| cagr | -0.8899 |
| net_avg_win | 29.0308 |
| net_avg_loss | -44.9300 |
| avg_hold_time_bars | 8.1610 |
| exposure | 0.4563 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
