# EMA Hourly Continuation — MBL/USDT P8_20

**Symbol:** MBL/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 975 |
| net_profit_factor | 0.1895 |
| net_win_rate | 0.3128 |
| gross_profit_factor | 0.5904 |
| gross_win_rate | 0.3487 |
| sharpe_ratio | -19.3977 |
| sortino_ratio | -11.8926 |
| max_drawdown | 0.9998 |
| cagr | -0.9982 |
| net_avg_win | 7.6642 |
| net_avg_loss | -18.4119 |
| avg_hold_time_bars | 3.8113 |
| exposure | 0.3071 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
