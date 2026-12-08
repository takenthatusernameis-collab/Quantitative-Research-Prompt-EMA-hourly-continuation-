# EMA Hourly Continuation — TLM/USDT P21_50

**Symbol:** TLM/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 553 |
| net_profit_factor | 0.3821 |
| net_win_rate | 0.4195 |
| gross_profit_factor | 0.7326 |
| gross_win_rate | 0.4503 |
| sharpe_ratio | -8.3968 |
| sortino_ratio | -3.7330 |
| max_drawdown | 0.9284 |
| cagr | -0.8440 |
| net_avg_win | 24.6016 |
| net_avg_loss | -46.5385 |
| avg_hold_time_bars | 4.5208 |
| exposure | 0.2066 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
