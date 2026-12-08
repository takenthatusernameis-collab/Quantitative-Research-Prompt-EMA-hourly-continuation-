# EMA Hourly Continuation — DRIFT/USDT P12_34

**Symbol:** DRIFT/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 666 |
| net_profit_factor | 0.5876 |
| net_win_rate | 0.4715 |
| gross_profit_factor | 0.9849 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -6.5878 |
| sortino_ratio | -3.2505 |
| max_drawdown | 0.8984 |
| cagr | -0.7908 |
| net_avg_win | 40.0530 |
| net_avg_loss | -60.8048 |
| avg_hold_time_bars | 4.5120 |
| exposure | 0.2504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
