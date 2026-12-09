# EMA Hourly Continuation — SCR/USDT P21_26

**Symbol:** SCR/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 617 |
| net_profit_factor | 0.2409 |
| net_win_rate | 0.3938 |
| gross_profit_factor | 0.7614 |
| gross_win_rate | 0.4554 |
| sharpe_ratio | -12.6228 |
| sortino_ratio | -6.1223 |
| max_drawdown | 0.9884 |
| cagr | -0.9613 |
| net_avg_win | 12.9113 |
| net_avg_loss | -34.8164 |
| avg_hold_time_bars | 2.2593 |
| exposure | 0.1162 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
