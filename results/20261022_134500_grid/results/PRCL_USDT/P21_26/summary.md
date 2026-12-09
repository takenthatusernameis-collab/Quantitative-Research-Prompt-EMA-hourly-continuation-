# EMA Hourly Continuation — PRCL/USDT P21_26

**Symbol:** PRCL/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 678 |
| net_profit_factor | 0.2938 |
| net_win_rate | 0.3481 |
| gross_profit_factor | 0.7015 |
| gross_win_rate | 0.3982 |
| sharpe_ratio | -13.9183 |
| sortino_ratio | -7.0364 |
| max_drawdown | 0.9934 |
| cagr | -0.9737 |
| net_avg_win | 17.5116 |
| net_avg_loss | -31.8259 |
| avg_hold_time_bars | 2.1799 |
| exposure | 0.1222 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
