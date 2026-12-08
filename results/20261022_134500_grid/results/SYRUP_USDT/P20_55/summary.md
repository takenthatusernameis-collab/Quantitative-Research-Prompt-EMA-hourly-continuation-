# EMA Hourly Continuation — SYRUP/USDT P20_55

**Symbol:** SYRUP/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 489 |
| net_profit_factor | 0.5733 |
| net_win_rate | 0.4703 |
| gross_profit_factor | 0.9088 |
| gross_win_rate | 0.4806 |
| sharpe_ratio | -5.1077 |
| sortino_ratio | -2.1456 |
| max_drawdown | 0.7695 |
| cagr | -0.6433 |
| net_avg_win | 44.3549 |
| net_avg_loss | -68.7000 |
| avg_hold_time_bars | 7.5849 |
| exposure | 0.3066 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
