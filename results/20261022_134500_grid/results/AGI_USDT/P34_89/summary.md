# EMA Hourly Continuation — AGI/USDT P34_89

**Symbol:** AGI/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 303 |
| net_profit_factor | 0.6486 |
| net_win_rate | 0.4851 |
| gross_profit_factor | 0.9983 |
| gross_win_rate | 0.4917 |
| sharpe_ratio | -3.2481 |
| sortino_ratio | -1.0914 |
| max_drawdown | 0.5220 |
| cagr | -0.3969 |
| net_avg_win | 62.7536 |
| net_avg_loss | -91.1699 |
| avg_hold_time_bars | 11.8449 |
| exposure | 0.2991 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
