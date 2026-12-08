# EMA Hourly Continuation — WELL/USDT P21_55

**Symbol:** WELL/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.4685 |
| net_win_rate | 0.4387 |
| gross_profit_factor | 0.8771 |
| gross_win_rate | 0.4623 |
| sharpe_ratio | -6.4841 |
| sortino_ratio | -2.5332 |
| max_drawdown | 0.8256 |
| cagr | -0.7162 |
| net_avg_win | 38.9528 |
| net_avg_loss | -64.9737 |
| avg_hold_time_bars | 7.5778 |
| exposure | 0.2677 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
