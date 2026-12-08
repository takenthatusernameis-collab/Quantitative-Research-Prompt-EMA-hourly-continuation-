# EMA Hourly Continuation — KAIA/USDT P21_89

**Symbol:** KAIA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.3760 |
| net_win_rate | 0.4073 |
| gross_profit_factor | 0.7387 |
| gross_win_rate | 0.4178 |
| sharpe_ratio | -7.6528 |
| sortino_ratio | -2.8292 |
| max_drawdown | 0.8710 |
| cagr | -0.7668 |
| net_avg_win | 33.4571 |
| net_avg_loss | -61.1478 |
| avg_hold_time_bars | 13.3029 |
| exposure | 0.4211 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
