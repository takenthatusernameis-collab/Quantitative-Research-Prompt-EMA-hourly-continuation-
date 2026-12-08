# EMA Hourly Continuation — BANANA/USDT P34_50

**Symbol:** BANANA/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.4098 |
| net_win_rate | 0.4122 |
| gross_profit_factor | 0.8970 |
| gross_win_rate | 0.4561 |
| sharpe_ratio | -9.4273 |
| sortino_ratio | -4.1622 |
| max_drawdown | 0.9425 |
| cagr | -0.8713 |
| net_avg_win | 30.2502 |
| net_avg_loss | -51.7682 |
| avg_hold_time_bars | 3.3378 |
| exposure | 0.1446 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
