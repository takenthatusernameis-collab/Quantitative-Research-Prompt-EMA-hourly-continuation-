# EMA Hourly Continuation — MAVIA/USDT P26_34

**Symbol:** MAVIA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 671 |
| net_profit_factor | 0.2941 |
| net_win_rate | 0.3800 |
| gross_profit_factor | 0.7462 |
| gross_win_rate | 0.4143 |
| sharpe_ratio | -13.5895 |
| sortino_ratio | -6.8968 |
| max_drawdown | 0.9930 |
| cagr | -0.9720 |
| net_avg_win | 16.2125 |
| net_avg_loss | -33.7967 |
| avg_hold_time_bars | 2.4665 |
| exposure | 0.1379 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
