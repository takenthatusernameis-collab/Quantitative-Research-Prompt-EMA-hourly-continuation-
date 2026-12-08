# EMA Hourly Continuation — TLM/USDT P144_200

**Symbol:** TLM/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.4370 |
| net_win_rate | 0.4319 |
| gross_profit_factor | 0.8626 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -6.1501 |
| sortino_ratio | -2.0202 |
| max_drawdown | 0.7633 |
| cagr | -0.6395 |
| net_avg_win | 45.1230 |
| net_avg_loss | -78.4918 |
| avg_hold_time_bars | 4.6346 |
| exposure | 0.1153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
