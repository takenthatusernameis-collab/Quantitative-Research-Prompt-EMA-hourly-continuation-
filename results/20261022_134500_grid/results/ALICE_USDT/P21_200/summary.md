# EMA Hourly Continuation — ALICE/USDT P21_200

**Symbol:** ALICE/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.6472 |
| net_win_rate | 0.4771 |
| gross_profit_factor | 0.9222 |
| gross_win_rate | 0.4869 |
| sharpe_ratio | -3.0128 |
| sortino_ratio | -1.0039 |
| max_drawdown | 0.5122 |
| cagr | -0.3782 |
| net_avg_win | 60.1025 |
| net_avg_loss | -84.7397 |
| avg_hold_time_bars | 20.2320 |
| exposure | 0.5159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
