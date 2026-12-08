# EMA Hourly Continuation — CVC/USDT P21_50

**Symbol:** CVC/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.4319 |
| net_win_rate | 0.4541 |
| gross_profit_factor | 0.8808 |
| gross_win_rate | 0.4617 |
| sharpe_ratio | -6.6108 |
| sortino_ratio | -2.4712 |
| max_drawdown | 0.8244 |
| cagr | -0.7156 |
| net_avg_win | 35.0760 |
| net_avg_loss | -67.5563 |
| avg_hold_time_bars | 8.6250 |
| exposure | 0.2818 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
