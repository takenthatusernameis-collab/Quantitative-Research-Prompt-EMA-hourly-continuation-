# EMA Hourly Continuation — ORAI/USDT P20_50

**Symbol:** ORAI/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.5615 |
| net_win_rate | 0.4450 |
| gross_profit_factor | 0.8953 |
| gross_win_rate | 0.4501 |
| sharpe_ratio | -6.5718 |
| sortino_ratio | -3.0404 |
| max_drawdown | 0.8660 |
| cagr | -0.7683 |
| net_avg_win | 42.1102 |
| net_avg_loss | -60.1384 |
| avg_hold_time_bars | 4.9662 |
| exposure | 0.2446 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
