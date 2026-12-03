# EMA Hourly Continuation — SUKU/USDT P20_21

**Symbol:** SUKU/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 939 |
| net_profit_factor | 0.1567 |
| net_win_rate | 0.2993 |
| gross_profit_factor | 0.6844 |
| gross_win_rate | 0.3834 |
| sharpe_ratio | -15.1804 |
| sortino_ratio | -6.9897 |
| max_drawdown | 0.9999 |
| cagr | -0.9799 |
| net_avg_win | 6.6119 |
| net_avg_loss | -18.0203 |
| avg_hold_time_bars | 3.2194 |
| exposure | 0.1374 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
