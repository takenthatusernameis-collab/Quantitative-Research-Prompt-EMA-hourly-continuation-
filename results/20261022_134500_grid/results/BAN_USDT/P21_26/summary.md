# EMA Hourly Continuation — BAN/USDT P21_26

**Symbol:** BAN/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 643 |
| net_profit_factor | 0.1979 |
| net_win_rate | 0.3250 |
| gross_profit_factor | 0.5993 |
| gross_win_rate | 0.4059 |
| sharpe_ratio | -15.0941 |
| sortino_ratio | -7.5531 |
| max_drawdown | 0.9958 |
| cagr | -0.9817 |
| net_avg_win | 11.7530 |
| net_avg_loss | -28.6050 |
| avg_hold_time_bars | 3.0016 |
| exposure | 0.1608 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
