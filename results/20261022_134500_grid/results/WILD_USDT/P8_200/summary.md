# EMA Hourly Continuation — WILD/USDT P8_200

**Symbol:** WILD/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 63 |
| net_profit_factor | 1.2724 |
| net_win_rate | 0.6190 |
| gross_profit_factor | 1.6078 |
| gross_win_rate | 0.6190 |
| sharpe_ratio | 0.8045 |
| sortino_ratio | 0.1284 |
| max_drawdown | 0.0712 |
| cagr | 0.0526 |
| net_avg_win | 87.1758 |
| net_avg_loss | -111.3296 |
| avg_hold_time_bars | 173.1905 |
| exposure | 0.9093 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
