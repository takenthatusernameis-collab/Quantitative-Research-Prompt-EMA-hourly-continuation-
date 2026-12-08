# EMA Hourly Continuation — TOSHI/USDT P8_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.6030 |
| net_win_rate | 0.4606 |
| gross_profit_factor | 0.8715 |
| gross_win_rate | 0.4685 |
| sharpe_ratio | -3.2462 |
| sortino_ratio | -0.9839 |
| max_drawdown | 0.4992 |
| cagr | -0.3707 |
| net_avg_win | 61.3363 |
| net_avg_loss | -86.8716 |
| avg_hold_time_bars | 35.4449 |
| exposure | 0.7441 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
