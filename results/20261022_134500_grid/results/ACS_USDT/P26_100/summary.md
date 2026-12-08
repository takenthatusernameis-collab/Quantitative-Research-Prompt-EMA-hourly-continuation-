# EMA Hourly Continuation — ACS/USDT P26_100

**Symbol:** ACS/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 500 |
| net_profit_factor | 0.3025 |
| net_win_rate | 0.3400 |
| gross_profit_factor | 0.4984 |
| gross_win_rate | 0.3500 |
| sharpe_ratio | -10.3953 |
| sortino_ratio | -4.3915 |
| max_drawdown | 0.9526 |
| cagr | -0.8896 |
| net_avg_win | 24.2937 |
| net_avg_loss | -41.3725 |
| avg_hold_time_bars | 9.8440 |
| exposure | 0.4068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
