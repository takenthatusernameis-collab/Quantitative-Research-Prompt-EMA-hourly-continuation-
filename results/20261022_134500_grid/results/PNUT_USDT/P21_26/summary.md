# EMA Hourly Continuation — PNUT/USDT P21_26

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 657 |
| net_profit_factor | 0.2855 |
| net_win_rate | 0.3714 |
| gross_profit_factor | 0.8489 |
| gross_win_rate | 0.4323 |
| sharpe_ratio | -13.7923 |
| sortino_ratio | -6.8888 |
| max_drawdown | 0.9936 |
| cagr | -0.9742 |
| net_avg_win | 16.2710 |
| net_avg_loss | -33.6708 |
| avg_hold_time_bars | 2.3592 |
| exposure | 0.1281 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
