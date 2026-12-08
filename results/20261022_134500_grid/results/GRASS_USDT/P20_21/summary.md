# EMA Hourly Continuation — GRASS/USDT P20_21

**Symbol:** GRASS/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 707 |
| net_profit_factor | 0.2230 |
| net_win_rate | 0.3409 |
| gross_profit_factor | 0.8131 |
| gross_win_rate | 0.4074 |
| sharpe_ratio | -15.7104 |
| sortino_ratio | -8.2561 |
| max_drawdown | 0.9979 |
| cagr | -0.9890 |
| net_avg_win | 11.8819 |
| net_avg_loss | -27.5594 |
| avg_hold_time_bars | 1.7779 |
| exposure | 0.1047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
