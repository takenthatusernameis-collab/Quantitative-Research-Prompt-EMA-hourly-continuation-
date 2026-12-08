# EMA Hourly Continuation — LYX/USDT P21_26

**Symbol:** LYX/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 754 |
| net_profit_factor | 0.1942 |
| net_win_rate | 0.2732 |
| gross_profit_factor | 0.4645 |
| gross_win_rate | 0.3103 |
| sharpe_ratio | -17.8042 |
| sortino_ratio | -9.6072 |
| max_drawdown | 0.9991 |
| cagr | -0.9938 |
| net_avg_win | 11.6894 |
| net_avg_loss | -22.6250 |
| avg_hold_time_bars | 2.2546 |
| exposure | 0.1417 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
