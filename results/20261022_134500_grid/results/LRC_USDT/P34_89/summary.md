# EMA Hourly Continuation — LRC/USDT P34_89

**Symbol:** LRC/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3971 |
| net_win_rate | 0.3973 |
| gross_profit_factor | 0.7250 |
| gross_win_rate | 0.4089 |
| sharpe_ratio | -8.7007 |
| sortino_ratio | -3.7649 |
| max_drawdown | 0.9219 |
| cagr | -0.8436 |
| net_avg_win | 29.5993 |
| net_avg_loss | -49.1318 |
| avg_hold_time_bars | 5.8605 |
| exposure | 0.2520 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
