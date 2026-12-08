# EMA Hourly Continuation — KAIA/USDT P21_55

**Symbol:** KAIA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3858 |
| net_win_rate | 0.4283 |
| gross_profit_factor | 0.9071 |
| gross_win_rate | 0.4554 |
| sharpe_ratio | -8.9333 |
| sortino_ratio | -3.8246 |
| max_drawdown | 0.9386 |
| cagr | -0.8622 |
| net_avg_win | 26.5774 |
| net_avg_loss | -51.6131 |
| avg_hold_time_bars | 5.9748 |
| exposure | 0.2548 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
