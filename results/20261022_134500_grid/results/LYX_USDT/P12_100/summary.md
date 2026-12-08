# EMA Hourly Continuation — LYX/USDT P12_100

**Symbol:** LYX/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 512 |
| net_profit_factor | 0.5879 |
| net_win_rate | 0.4277 |
| gross_profit_factor | 0.7945 |
| gross_win_rate | 0.4355 |
| sharpe_ratio | -5.5995 |
| sortino_ratio | -2.4124 |
| max_drawdown | 0.8037 |
| cagr | -0.6790 |
| net_avg_win | 51.4044 |
| net_avg_loss | -65.3554 |
| avg_hold_time_bars | 13.0352 |
| exposure | 0.5562 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
