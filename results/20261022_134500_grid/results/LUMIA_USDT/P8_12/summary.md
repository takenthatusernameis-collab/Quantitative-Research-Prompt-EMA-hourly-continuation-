# EMA Hourly Continuation — LUMIA/USDT P8_12

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 774 |
| net_profit_factor | 0.2699 |
| net_win_rate | 0.3773 |
| gross_profit_factor | 0.6512 |
| gross_win_rate | 0.4083 |
| sharpe_ratio | -13.7258 |
| sortino_ratio | -7.3863 |
| max_drawdown | 0.9946 |
| cagr | -0.9771 |
| net_avg_win | 12.5923 |
| net_avg_loss | -28.2627 |
| avg_hold_time_bars | 5.5413 |
| exposure | 0.3545 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
