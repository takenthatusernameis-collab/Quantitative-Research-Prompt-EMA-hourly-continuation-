# EMA Hourly Continuation — ESE/USDT P12_50

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 924 |
| net_profit_factor | 0.4939 |
| net_win_rate | 0.4610 |
| gross_profit_factor | 0.8091 |
| gross_win_rate | 0.4665 |
| sharpe_ratio | -6.3300 |
| sortino_ratio | -2.6779 |
| max_drawdown | 0.9681 |
| cagr | -0.7410 |
| net_avg_win | 22.1420 |
| net_avg_loss | -38.3460 |
| avg_hold_time_bars | 9.3203 |
| exposure | 0.3915 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
