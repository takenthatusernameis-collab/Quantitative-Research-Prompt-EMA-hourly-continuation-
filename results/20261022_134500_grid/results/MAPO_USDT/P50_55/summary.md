# EMA Hourly Continuation — MAPO/USDT P50_55

**Symbol:** MAPO/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.0561 |
| net_win_rate | 0.1572 |
| gross_profit_factor | 0.5093 |
| gross_win_rate | 0.2448 |
| sharpe_ratio | -17.4580 |
| sortino_ratio | -8.0606 |
| max_drawdown | 0.9982 |
| cagr | -0.9901 |
| net_avg_win | 9.7295 |
| net_avg_loss | -32.3411 |
| avg_hold_time_bars | 2.5954 |
| exposure | 0.0839 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
