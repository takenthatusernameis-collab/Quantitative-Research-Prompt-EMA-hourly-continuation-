# EMA Hourly Continuation — MBL/USDT P34_50

**Symbol:** MBL/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 522 |
| net_profit_factor | 0.1050 |
| net_win_rate | 0.2701 |
| gross_profit_factor | 0.3781 |
| gross_win_rate | 0.3142 |
| sharpe_ratio | -15.1935 |
| sortino_ratio | -6.9589 |
| max_drawdown | 0.9936 |
| cagr | -0.9739 |
| net_avg_win | 8.2696 |
| net_avg_loss | -29.1363 |
| avg_hold_time_bars | 5.7011 |
| exposure | 0.2460 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
