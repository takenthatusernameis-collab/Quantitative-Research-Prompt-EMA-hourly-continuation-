# EMA Hourly Continuation — XRD/USDT P21_55

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.3531 |
| net_win_rate | 0.3737 |
| gross_profit_factor | 0.6080 |
| gross_win_rate | 0.3799 |
| sharpe_ratio | -9.2418 |
| sortino_ratio | -3.8504 |
| max_drawdown | 0.9352 |
| cagr | -0.8616 |
| net_avg_win | 27.9924 |
| net_avg_loss | -47.3071 |
| avg_hold_time_bars | 7.7577 |
| exposure | 0.3148 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
