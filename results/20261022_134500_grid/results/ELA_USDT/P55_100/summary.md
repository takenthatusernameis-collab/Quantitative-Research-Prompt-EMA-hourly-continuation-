# EMA Hourly Continuation — ELA/USDT P55_100

**Symbol:** ELA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 405 |
| net_profit_factor | 0.3440 |
| net_win_rate | 0.3926 |
| gross_profit_factor | 0.6554 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -7.9763 |
| sortino_ratio | -3.0843 |
| max_drawdown | 0.8753 |
| cagr | -0.7782 |
| net_avg_win | 28.7930 |
| net_avg_loss | -54.0952 |
| avg_hold_time_bars | 5.5926 |
| exposure | 0.1888 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
