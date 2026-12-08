# EMA Hourly Continuation — TLOS/USDT P21_26

**Symbol:** TLOS/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 460 |
| net_profit_factor | 0.1481 |
| net_win_rate | 0.2630 |
| gross_profit_factor | 0.7183 |
| gross_win_rate | 0.3674 |
| sharpe_ratio | -16.1682 |
| sortino_ratio | -7.4361 |
| max_drawdown | 0.9973 |
| cagr | -0.9865 |
| net_avg_win | 14.3327 |
| net_avg_loss | -34.5333 |
| avg_hold_time_bars | 2.6261 |
| exposure | 0.1007 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
