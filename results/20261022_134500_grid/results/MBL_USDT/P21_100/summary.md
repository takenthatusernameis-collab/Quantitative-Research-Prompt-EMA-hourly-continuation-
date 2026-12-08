# EMA Hourly Continuation — MBL/USDT P21_100

**Symbol:** MBL/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 448 |
| net_profit_factor | 0.2325 |
| net_win_rate | 0.3549 |
| gross_profit_factor | 0.5337 |
| gross_win_rate | 0.3795 |
| sharpe_ratio | -9.9450 |
| sortino_ratio | -4.0120 |
| max_drawdown | 0.9416 |
| cagr | -0.8706 |
| net_avg_win | 17.9228 |
| net_avg_loss | -42.4080 |
| avg_hold_time_bars | 12.3103 |
| exposure | 0.4558 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
