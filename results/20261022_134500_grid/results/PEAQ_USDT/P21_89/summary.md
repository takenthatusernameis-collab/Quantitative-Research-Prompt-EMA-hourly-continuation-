# EMA Hourly Continuation — PEAQ/USDT P21_89

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.6039 |
| net_win_rate | 0.4803 |
| gross_profit_factor | 0.8914 |
| gross_win_rate | 0.4882 |
| sharpe_ratio | -3.6189 |
| sortino_ratio | -1.3460 |
| max_drawdown | 0.6188 |
| cagr | -0.4727 |
| net_avg_win | 48.6324 |
| net_avg_loss | -74.4346 |
| avg_hold_time_bars | 11.7480 |
| exposure | 0.3730 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
