# EMA Hourly Continuation — LYX/USDT P89_100

**Symbol:** LYX/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 357 |
| net_profit_factor | 0.1983 |
| net_win_rate | 0.2633 |
| gross_profit_factor | 0.4129 |
| gross_win_rate | 0.2885 |
| sharpe_ratio | -11.7546 |
| sortino_ratio | -4.3859 |
| max_drawdown | 0.9527 |
| cagr | -0.8922 |
| net_avg_win | 25.0751 |
| net_avg_loss | -45.1852 |
| avg_hold_time_bars | 2.4538 |
| exposure | 0.0730 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
