# EMA Hourly Continuation — KRL/USDT P26_55

**Symbol:** KRL/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.1647 |
| net_win_rate | 0.3086 |
| gross_profit_factor | 0.7076 |
| gross_win_rate | 0.4115 |
| sharpe_ratio | -10.4907 |
| sortino_ratio | -3.3737 |
| max_drawdown | 0.9276 |
| cagr | -0.8530 |
| net_avg_win | 24.3817 |
| net_avg_loss | -66.1003 |
| avg_hold_time_bars | 12.0082 |
| exposure | 0.2432 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
