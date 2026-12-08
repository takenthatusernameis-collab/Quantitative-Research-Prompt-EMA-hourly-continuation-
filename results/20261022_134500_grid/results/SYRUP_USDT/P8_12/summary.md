# EMA Hourly Continuation — SYRUP/USDT P8_12

**Symbol:** SYRUP/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 963 |
| net_profit_factor | 0.3238 |
| net_win_rate | 0.3998 |
| gross_profit_factor | 0.9453 |
| gross_win_rate | 0.4569 |
| sharpe_ratio | -15.1429 |
| sortino_ratio | -9.0317 |
| max_drawdown | 0.9986 |
| cagr | -0.9913 |
| net_avg_win | 12.4221 |
| net_avg_loss | -25.5506 |
| avg_hold_time_bars | 2.0613 |
| exposure | 0.1641 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
