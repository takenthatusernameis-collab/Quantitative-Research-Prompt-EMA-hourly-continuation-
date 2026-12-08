# EMA Hourly Continuation — LYX/USDT P21_100

**Symbol:** LYX/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.5790 |
| net_win_rate | 0.4273 |
| gross_profit_factor | 0.7932 |
| gross_win_rate | 0.4340 |
| sharpe_ratio | -5.3192 |
| sortino_ratio | -2.1421 |
| max_drawdown | 0.7802 |
| cagr | -0.6346 |
| net_avg_win | 53.8662 |
| net_avg_loss | -69.4154 |
| avg_hold_time_bars | 11.6286 |
| exposure | 0.4332 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
