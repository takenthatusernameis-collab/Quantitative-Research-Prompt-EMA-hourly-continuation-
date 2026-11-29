# EMA Hourly Continuation — HEART/USDT P8_20

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1347 |
| net_profit_factor | 0.3674 |
| net_win_rate | 0.3942 |
| gross_profit_factor | 0.8055 |
| gross_win_rate | 0.4172 |
| sharpe_ratio | -12.0880 |
| sortino_ratio | -6.2496 |
| max_drawdown | 0.9997 |
| cagr | -0.9614 |
| net_avg_win | 10.9334 |
| net_avg_loss | -19.3662 |
| avg_hold_time_bars | 3.8612 |
| exposure | 0.2364 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
