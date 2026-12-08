# EMA Hourly Continuation — XRD/USDT P26_200

**Symbol:** XRD/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 186 |
| net_profit_factor | 0.5226 |
| net_win_rate | 0.4140 |
| gross_profit_factor | 0.6988 |
| gross_win_rate | 0.4140 |
| sharpe_ratio | -3.5573 |
| sortino_ratio | -0.9171 |
| max_drawdown | 0.4913 |
| cagr | -0.3562 |
| net_avg_win | 64.3777 |
| net_avg_loss | -87.0286 |
| avg_hold_time_bars | 39.5699 |
| exposure | 0.6133 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
