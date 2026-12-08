# EMA Hourly Continuation — PEAQ/USDT P8_144

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.7573 |
| net_win_rate | 0.5052 |
| gross_profit_factor | 1.0158 |
| gross_win_rate | 0.5052 |
| sharpe_ratio | -1.9954 |
| sortino_ratio | -0.6512 |
| max_drawdown | 0.4180 |
| cagr | -0.2652 |
| net_avg_win | 73.0751 |
| net_avg_loss | -98.5081 |
| avg_hold_time_bars | 29.6873 |
| exposure | 0.7199 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
