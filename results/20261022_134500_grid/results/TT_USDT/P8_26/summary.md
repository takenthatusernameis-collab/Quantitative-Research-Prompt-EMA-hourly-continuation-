# EMA Hourly Continuation — TT/USDT P8_26

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1561 |
| net_profit_factor | 0.2373 |
| net_win_rate | 0.2921 |
| gross_profit_factor | 0.5548 |
| gross_win_rate | 0.3081 |
| sharpe_ratio | -16.8702 |
| sortino_ratio | -9.4917 |
| max_drawdown | 1.0000 |
| cagr | -0.9916 |
| net_avg_win | 6.8236 |
| net_avg_loss | -11.8656 |
| avg_hold_time_bars | 4.8507 |
| exposure | 0.3426 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
