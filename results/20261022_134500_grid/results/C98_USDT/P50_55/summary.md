# EMA Hourly Continuation — C98/USDT P50_55

**Symbol:** C98/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.2405 |
| net_win_rate | 0.3508 |
| gross_profit_factor | 0.7917 |
| gross_win_rate | 0.4307 |
| sharpe_ratio | -11.9387 |
| sortino_ratio | -5.1599 |
| max_drawdown | 0.9736 |
| cagr | -0.9297 |
| net_avg_win | 18.4648 |
| net_avg_loss | -41.4890 |
| avg_hold_time_bars | 2.6555 |
| exposure | 0.1053 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
