# EMA Hourly Continuation — POLS/USDT P20_55

**Symbol:** POLS/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 621 |
| net_profit_factor | 0.3403 |
| net_win_rate | 0.3140 |
| gross_profit_factor | 0.5971 |
| gross_win_rate | 0.3237 |
| sharpe_ratio | -12.5584 |
| sortino_ratio | -6.0133 |
| max_drawdown | 0.9823 |
| cagr | -0.9454 |
| net_avg_win | 25.9573 |
| net_avg_loss | -34.9189 |
| avg_hold_time_bars | 6.3446 |
| exposure | 0.3283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
