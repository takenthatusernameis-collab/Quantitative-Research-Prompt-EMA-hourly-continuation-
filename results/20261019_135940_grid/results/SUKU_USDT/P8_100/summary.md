# EMA Hourly Continuation — SUKU/USDT P8_100

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 742 |
| net_profit_factor | 0.6261 |
| net_win_rate | 0.4447 |
| gross_profit_factor | 0.9175 |
| gross_win_rate | 0.4501 |
| sharpe_ratio | -4.9143 |
| sortino_ratio | -1.8712 |
| max_drawdown | 0.8975 |
| cagr | -0.5937 |
| net_avg_win | 45.4515 |
| net_avg_loss | -58.1493 |
| avg_hold_time_bars | 16.4488 |
| exposure | 0.5548 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
