# EMA Hourly Continuation — SWELL/USDT P55_200

**Symbol:** SWELL/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.6136 |
| net_win_rate | 0.4596 |
| gross_profit_factor | 0.8727 |
| gross_win_rate | 0.4596 |
| sharpe_ratio | -3.6589 |
| sortino_ratio | -1.1769 |
| max_drawdown | 0.5772 |
| cagr | -0.4281 |
| net_avg_win | 64.8370 |
| net_avg_loss | -89.8813 |
| avg_hold_time_bars | 14.9649 |
| exposure | 0.3554 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
