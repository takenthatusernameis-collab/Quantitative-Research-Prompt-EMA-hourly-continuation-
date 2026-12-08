# EMA Hourly Continuation — DRIFT/USDT P21_200

**Symbol:** DRIFT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 139 |
| net_profit_factor | 1.0390 |
| net_win_rate | 0.5683 |
| gross_profit_factor | 1.3488 |
| gross_win_rate | 0.5755 |
| sharpe_ratio | 0.2479 |
| sortino_ratio | 0.0576 |
| max_drawdown | 0.1483 |
| cagr | 0.0201 |
| net_avg_win | 93.2924 |
| net_avg_loss | -118.2292 |
| avg_hold_time_bars | 61.3237 |
| exposure | 0.7103 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
