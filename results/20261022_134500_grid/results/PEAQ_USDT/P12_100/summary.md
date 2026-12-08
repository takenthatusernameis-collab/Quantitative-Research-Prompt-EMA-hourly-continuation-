# EMA Hourly Continuation — PEAQ/USDT P12_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.6442 |
| net_win_rate | 0.4812 |
| gross_profit_factor | 0.9171 |
| gross_win_rate | 0.4887 |
| sharpe_ratio | -3.3984 |
| sortino_ratio | -1.2832 |
| max_drawdown | 0.6067 |
| cagr | -0.4631 |
| net_avg_win | 54.0824 |
| net_avg_loss | -77.8654 |
| avg_hold_time_bars | 16.2707 |
| exposure | 0.5410 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
