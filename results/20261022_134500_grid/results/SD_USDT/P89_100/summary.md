# EMA Hourly Continuation — SD/USDT P89_100

**Symbol:** SD/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.2382 |
| net_win_rate | 0.2997 |
| gross_profit_factor | 0.6051 |
| gross_win_rate | 0.3394 |
| sharpe_ratio | -10.6136 |
| sortino_ratio | -3.7651 |
| max_drawdown | 0.9305 |
| cagr | -0.8544 |
| net_avg_win | 29.6683 |
| net_avg_loss | -53.3109 |
| avg_hold_time_bars | 4.3884 |
| exposure | 0.1186 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
