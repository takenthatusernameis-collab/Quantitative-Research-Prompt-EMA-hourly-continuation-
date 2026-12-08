# EMA Hourly Continuation — GRASS/USDT P21_50

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 539 |
| net_profit_factor | 0.5782 |
| net_win_rate | 0.4750 |
| gross_profit_factor | 1.0112 |
| gross_win_rate | 0.4898 |
| sharpe_ratio | -5.4308 |
| sortino_ratio | -2.3995 |
| max_drawdown | 0.8014 |
| cagr | -0.6849 |
| net_avg_win | 42.5432 |
| net_avg_loss | -66.5543 |
| avg_hold_time_bars | 5.8980 |
| exposure | 0.2649 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
