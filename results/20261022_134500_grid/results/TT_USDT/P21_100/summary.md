# EMA Hourly Continuation — TT/USDT P21_100

**Symbol:** TT/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 869 |
| net_profit_factor | 0.4182 |
| net_win_rate | 0.3395 |
| gross_profit_factor | 0.6982 |
| gross_win_rate | 0.3498 |
| sharpe_ratio | -9.5193 |
| sortino_ratio | -3.9506 |
| max_drawdown | 0.9922 |
| cagr | -0.8508 |
| net_avg_win | 24.1634 |
| net_avg_loss | -29.6965 |
| avg_hold_time_bars | 11.9310 |
| exposure | 0.4692 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
