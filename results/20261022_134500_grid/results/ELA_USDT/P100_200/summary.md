# EMA Hourly Continuation — ELA/USDT P100_200

**Symbol:** ELA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.5761 |
| net_win_rate | 0.4556 |
| gross_profit_factor | 0.8612 |
| gross_win_rate | 0.4556 |
| sharpe_ratio | -3.8702 |
| sortino_ratio | -1.2268 |
| max_drawdown | 0.5519 |
| cagr | -0.4346 |
| net_avg_win | 59.8801 |
| net_avg_loss | -86.9772 |
| avg_hold_time_bars | 11.1926 |
| exposure | 0.2518 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
