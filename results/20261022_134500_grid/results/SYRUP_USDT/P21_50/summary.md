# EMA Hourly Continuation — SYRUP/USDT P21_50

**Symbol:** SYRUP/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 518 |
| net_profit_factor | 0.5377 |
| net_win_rate | 0.4691 |
| gross_profit_factor | 0.9043 |
| gross_win_rate | 0.4826 |
| sharpe_ratio | -5.7640 |
| sortino_ratio | -2.4842 |
| max_drawdown | 0.8229 |
| cagr | -0.7035 |
| net_avg_win | 38.9337 |
| net_avg_loss | -63.9822 |
| avg_hold_time_bars | 5.9189 |
| exposure | 0.2534 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
