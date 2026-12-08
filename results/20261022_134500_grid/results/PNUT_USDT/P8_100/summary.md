# EMA Hourly Continuation — PNUT/USDT P8_100

**Symbol:** PNUT/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 361 |
| net_profit_factor | 0.4689 |
| net_win_rate | 0.4155 |
| gross_profit_factor | 0.7370 |
| gross_win_rate | 0.4321 |
| sharpe_ratio | -5.7833 |
| sortino_ratio | -2.0755 |
| max_drawdown | 0.7501 |
| cagr | -0.6333 |
| net_avg_win | 44.1390 |
| net_avg_loss | -66.9123 |
| avg_hold_time_bars | 22.4100 |
| exposure | 0.6687 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
