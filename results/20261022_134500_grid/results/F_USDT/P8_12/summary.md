# EMA Hourly Continuation — F/USDT P8_12

**Symbol:** F/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 971 |
| net_profit_factor | 0.2356 |
| net_win_rate | 0.3718 |
| gross_profit_factor | 0.6754 |
| gross_win_rate | 0.4356 |
| sharpe_ratio | -16.8697 |
| sortino_ratio | -10.2367 |
| max_drawdown | 0.9994 |
| cagr | -0.9956 |
| net_avg_win | 8.5334 |
| net_avg_loss | -21.4339 |
| avg_hold_time_bars | 2.3769 |
| exposure | 0.1923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
