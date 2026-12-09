# EMA Hourly Continuation — NAVX/USDT P8_20

**Symbol:** NAVX/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 873 |
| net_profit_factor | 0.3352 |
| net_win_rate | 0.3425 |
| gross_profit_factor | 0.6486 |
| gross_win_rate | 0.3620 |
| sharpe_ratio | -14.7650 |
| sortino_ratio | -8.3906 |
| max_drawdown | 0.9968 |
| cagr | -0.9848 |
| net_avg_win | 16.8085 |
| net_avg_loss | -26.1211 |
| avg_hold_time_bars | 3.8843 |
| exposure | 0.2826 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
