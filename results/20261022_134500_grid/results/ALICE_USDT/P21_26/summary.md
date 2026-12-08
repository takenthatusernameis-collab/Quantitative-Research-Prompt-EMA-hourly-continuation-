# EMA Hourly Continuation — ALICE/USDT P21_26

**Symbol:** ALICE/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 650 |
| net_profit_factor | 0.2237 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.6967 |
| gross_win_rate | 0.4092 |
| sharpe_ratio | -14.8922 |
| sortino_ratio | -7.5302 |
| max_drawdown | 0.9954 |
| cagr | -0.9802 |
| net_avg_win | 13.0356 |
| net_avg_loss | -29.8173 |
| avg_hold_time_bars | 2.2231 |
| exposure | 0.1204 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
