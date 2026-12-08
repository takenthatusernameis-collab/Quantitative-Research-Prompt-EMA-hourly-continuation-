# EMA Hourly Continuation — WELL/USDT P8_26

**Symbol:** WELL/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 730 |
| net_profit_factor | 0.4549 |
| net_win_rate | 0.4288 |
| gross_profit_factor | 0.8796 |
| gross_win_rate | 0.4493 |
| sharpe_ratio | -9.3779 |
| sortino_ratio | -4.8003 |
| max_drawdown | 0.9630 |
| cagr | -0.9087 |
| net_avg_win | 25.6629 |
| net_avg_loss | -42.3404 |
| avg_hold_time_bars | 5.5151 |
| exposure | 0.3355 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
