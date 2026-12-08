# EMA Hourly Continuation — GHX/USDT P8_12

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 910 |
| net_profit_factor | 0.1193 |
| net_win_rate | 0.2681 |
| gross_profit_factor | 0.4401 |
| gross_win_rate | 0.3352 |
| sharpe_ratio | -21.3710 |
| sortino_ratio | -13.0298 |
| max_drawdown | 0.9999 |
| cagr | -0.9992 |
| net_avg_win | 5.5537 |
| net_avg_loss | -17.0489 |
| avg_hold_time_bars | 2.6308 |
| exposure | 0.1995 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
