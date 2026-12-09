# EMA Hourly Continuation — LMWR/USDT P21_55

**Symbol:** LMWR/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 586 |
| net_profit_factor | 0.3915 |
| net_win_rate | 0.4334 |
| gross_profit_factor | 0.7823 |
| gross_win_rate | 0.4556 |
| sharpe_ratio | -8.5134 |
| sortino_ratio | -3.9342 |
| max_drawdown | 0.9305 |
| cagr | -0.8548 |
| net_avg_win | 23.5279 |
| net_avg_loss | -45.9778 |
| avg_hold_time_bars | 6.0222 |
| exposure | 0.2941 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
