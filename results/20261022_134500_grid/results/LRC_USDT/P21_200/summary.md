# EMA Hourly Continuation — LRC/USDT P21_200

**Symbol:** LRC/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.5081 |
| net_win_rate | 0.4098 |
| gross_profit_factor | 0.6986 |
| gross_win_rate | 0.4098 |
| sharpe_ratio | -5.1604 |
| sortino_ratio | -1.7826 |
| max_drawdown | 0.6933 |
| cagr | -0.5697 |
| net_avg_win | 52.8072 |
| net_avg_loss | -72.1533 |
| avg_hold_time_bars | 21.6972 |
| exposure | 0.5913 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
