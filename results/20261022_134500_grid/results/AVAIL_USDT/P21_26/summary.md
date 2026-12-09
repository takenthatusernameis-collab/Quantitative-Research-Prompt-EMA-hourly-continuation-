# EMA Hourly Continuation — AVAIL/USDT P21_26

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 626 |
| net_profit_factor | 0.1601 |
| net_win_rate | 0.3051 |
| gross_profit_factor | 0.6904 |
| gross_win_rate | 0.3898 |
| sharpe_ratio | -16.7470 |
| sortino_ratio | -8.5386 |
| max_drawdown | 0.9984 |
| cagr | -0.9908 |
| net_avg_win | 9.9624 |
| net_avg_loss | -27.3255 |
| avg_hold_time_bars | 3.2412 |
| exposure | 0.1691 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
