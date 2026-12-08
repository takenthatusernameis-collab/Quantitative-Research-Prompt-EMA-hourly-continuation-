# EMA Hourly Continuation — SYRUP/USDT P8_34

**Symbol:** SYRUP/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 697 |
| net_profit_factor | 0.5575 |
| net_win_rate | 0.4706 |
| gross_profit_factor | 0.9111 |
| gross_win_rate | 0.4806 |
| sharpe_ratio | -6.5334 |
| sortino_ratio | -3.2696 |
| max_drawdown | 0.8959 |
| cagr | -0.7945 |
| net_avg_win | 34.0933 |
| net_avg_loss | -54.3578 |
| avg_hold_time_bars | 6.4978 |
| exposure | 0.3743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
