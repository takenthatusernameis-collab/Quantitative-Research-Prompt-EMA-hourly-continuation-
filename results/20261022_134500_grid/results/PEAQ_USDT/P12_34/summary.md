# EMA Hourly Continuation — PEAQ/USDT P12_34

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 667 |
| net_profit_factor | 0.5146 |
| net_win_rate | 0.4588 |
| gross_profit_factor | 0.8436 |
| gross_win_rate | 0.4678 |
| sharpe_ratio | -7.0232 |
| sortino_ratio | -3.4378 |
| max_drawdown | 0.9054 |
| cagr | -0.8137 |
| net_avg_win | 31.1740 |
| net_avg_loss | -51.3531 |
| avg_hold_time_bars | 4.8051 |
| exposure | 0.2671 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
