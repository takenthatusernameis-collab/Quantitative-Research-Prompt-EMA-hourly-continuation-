# EMA Hourly Continuation — CAT/USDT P20_50

**Symbol:** CAT/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 605 |
| net_profit_factor | 0.4265 |
| net_win_rate | 0.4066 |
| gross_profit_factor | 0.7286 |
| gross_win_rate | 0.4248 |
| sharpe_ratio | -9.0312 |
| sortino_ratio | -4.2720 |
| max_drawdown | 0.9417 |
| cagr | -0.8714 |
| net_avg_win | 28.4104 |
| net_avg_loss | -45.6458 |
| avg_hold_time_bars | 4.1008 |
| exposure | 0.2067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
