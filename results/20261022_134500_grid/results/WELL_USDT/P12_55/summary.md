# EMA Hourly Continuation — WELL/USDT P12_55

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.5318 |
| net_win_rate | 0.4475 |
| gross_profit_factor | 0.8871 |
| gross_win_rate | 0.4622 |
| sharpe_ratio | -6.0285 |
| sortino_ratio | -2.4970 |
| max_drawdown | 0.8130 |
| cagr | -0.7036 |
| net_avg_win | 43.2528 |
| net_avg_loss | -65.8652 |
| avg_hold_time_bars | 10.4433 |
| exposure | 0.4143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
