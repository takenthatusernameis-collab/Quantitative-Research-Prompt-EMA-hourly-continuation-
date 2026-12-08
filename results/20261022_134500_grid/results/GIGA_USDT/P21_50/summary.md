# EMA Hourly Continuation — GIGA/USDT P21_50

**Symbol:** GIGA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 522 |
| net_profit_factor | 0.5405 |
| net_win_rate | 0.4215 |
| gross_profit_factor | 0.8311 |
| gross_win_rate | 0.4330 |
| sharpe_ratio | -7.0064 |
| sortino_ratio | -3.0573 |
| max_drawdown | 0.8744 |
| cagr | -0.7659 |
| net_avg_win | 46.2664 |
| net_avg_loss | -62.3603 |
| avg_hold_time_bars | 5.5307 |
| exposure | 0.2386 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
