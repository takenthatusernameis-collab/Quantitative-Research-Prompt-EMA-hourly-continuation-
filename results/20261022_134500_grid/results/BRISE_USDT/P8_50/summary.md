# EMA Hourly Continuation — BRISE/USDT P8_50

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 828 |
| net_profit_factor | 0.3616 |
| net_win_rate | 0.3382 |
| gross_profit_factor | 0.5630 |
| gross_win_rate | 0.3394 |
| sharpe_ratio | -12.6540 |
| sortino_ratio | -7.0136 |
| max_drawdown | 0.9895 |
| cagr | -0.9633 |
| net_avg_win | 20.0087 |
| net_avg_loss | -28.2744 |
| avg_hold_time_bars | 6.1546 |
| exposure | 0.4247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
