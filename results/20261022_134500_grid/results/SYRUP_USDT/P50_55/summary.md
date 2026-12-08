# EMA Hourly Continuation — SYRUP/USDT P50_55

**Symbol:** SYRUP/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.2993 |
| net_win_rate | 0.4150 |
| gross_profit_factor | 0.8938 |
| gross_win_rate | 0.4757 |
| sharpe_ratio | -9.5751 |
| sortino_ratio | -3.7649 |
| max_drawdown | 0.9402 |
| cagr | -0.8657 |
| net_avg_win | 23.4231 |
| net_avg_loss | -55.5211 |
| avg_hold_time_bars | 2.3034 |
| exposure | 0.0784 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
