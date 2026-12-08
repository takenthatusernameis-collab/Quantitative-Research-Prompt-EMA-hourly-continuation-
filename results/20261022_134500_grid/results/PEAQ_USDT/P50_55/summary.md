# EMA Hourly Continuation — PEAQ/USDT P50_55

**Symbol:** PEAQ/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.2236 |
| net_win_rate | 0.3629 |
| gross_profit_factor | 0.6155 |
| gross_win_rate | 0.4178 |
| sharpe_ratio | -10.0593 |
| sortino_ratio | -3.8171 |
| max_drawdown | 0.9390 |
| cagr | -0.8666 |
| net_avg_win | 19.4071 |
| net_avg_loss | -49.4428 |
| avg_hold_time_bars | 2.5640 |
| exposure | 0.0818 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
