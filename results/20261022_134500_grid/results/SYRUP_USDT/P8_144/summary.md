# EMA Hourly Continuation — SYRUP/USDT P8_144

**Symbol:** SYRUP/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.7863 |
| net_win_rate | 0.5230 |
| gross_profit_factor | 1.0865 |
| gross_win_rate | 0.5230 |
| sharpe_ratio | -1.4916 |
| sortino_ratio | -0.4359 |
| max_drawdown | 0.3390 |
| cagr | -0.1916 |
| net_avg_win | 74.9386 |
| net_avg_loss | -104.4955 |
| avg_hold_time_bars | 38.6736 |
| exposure | 0.7639 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
