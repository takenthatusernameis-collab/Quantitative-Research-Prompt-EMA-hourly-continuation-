# EMA Hourly Continuation — PNUT/USDT P12_55

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 574 |
| net_profit_factor | 0.5391 |
| net_win_rate | 0.4564 |
| gross_profit_factor | 0.9096 |
| gross_win_rate | 0.4634 |
| sharpe_ratio | -6.8194 |
| sortino_ratio | -3.1048 |
| max_drawdown | 0.8819 |
| cagr | -0.7784 |
| net_avg_win | 39.0760 |
| net_avg_loss | -60.8641 |
| avg_hold_time_bars | 7.7526 |
| exposure | 0.3678 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
