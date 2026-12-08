# EMA Hourly Continuation — GRASS/USDT P20_26

**Symbol:** GRASS/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 694 |
| net_profit_factor | 0.3564 |
| net_win_rate | 0.4193 |
| gross_profit_factor | 0.9255 |
| gross_win_rate | 0.4568 |
| sharpe_ratio | -10.8499 |
| sortino_ratio | -5.5289 |
| max_drawdown | 0.9771 |
| cagr | -0.9352 |
| net_avg_win | 18.5832 |
| net_avg_loss | -37.6476 |
| avg_hold_time_bars | 2.1715 |
| exposure | 0.1256 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
