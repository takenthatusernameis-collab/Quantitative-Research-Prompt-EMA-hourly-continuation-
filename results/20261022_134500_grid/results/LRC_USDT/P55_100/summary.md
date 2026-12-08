# EMA Hourly Continuation — LRC/USDT P55_100

**Symbol:** LRC/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 426 |
| net_profit_factor | 0.4251 |
| net_win_rate | 0.4085 |
| gross_profit_factor | 0.8005 |
| gross_win_rate | 0.4225 |
| sharpe_ratio | -7.7107 |
| sortino_ratio | -3.0466 |
| max_drawdown | 0.8713 |
| cagr | -0.7748 |
| net_avg_win | 36.9764 |
| net_avg_loss | -60.0649 |
| avg_hold_time_bars | 5.2606 |
| exposure | 0.1867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
