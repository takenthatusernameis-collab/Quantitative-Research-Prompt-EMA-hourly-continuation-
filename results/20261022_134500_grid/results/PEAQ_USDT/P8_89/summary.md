# EMA Hourly Continuation — PEAQ/USDT P8_89

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.6703 |
| net_win_rate | 0.4911 |
| gross_profit_factor | 0.9471 |
| gross_win_rate | 0.4911 |
| sharpe_ratio | -3.2323 |
| sortino_ratio | -1.2179 |
| max_drawdown | 0.5833 |
| cagr | -0.4445 |
| net_avg_win | 57.9548 |
| net_avg_loss | -83.4490 |
| avg_hold_time_bars | 19.0329 |
| exposure | 0.6265 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
