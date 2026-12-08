# EMA Hourly Continuation — NAKA/USDT P8_20

**Symbol:** NAKA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 768 |
| net_profit_factor | 0.3030 |
| net_win_rate | 0.3893 |
| gross_profit_factor | 0.6837 |
| gross_win_rate | 0.4349 |
| sharpe_ratio | -12.9904 |
| sortino_ratio | -6.8617 |
| max_drawdown | 0.9936 |
| cagr | -0.9746 |
| net_avg_win | 14.4410 |
| net_avg_loss | -30.3894 |
| avg_hold_time_bars | 3.6107 |
| exposure | 0.2311 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
