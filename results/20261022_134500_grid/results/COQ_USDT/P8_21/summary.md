# EMA Hourly Continuation — COQ/USDT P8_21

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1094 |
| net_profit_factor | 0.3641 |
| net_win_rate | 0.3300 |
| gross_profit_factor | 0.6368 |
| gross_win_rate | 0.3382 |
| sharpe_ratio | -16.4723 |
| sortino_ratio | -10.4960 |
| max_drawdown | 0.9992 |
| cagr | -0.9943 |
| net_avg_win | 15.8446 |
| net_avg_loss | -21.4344 |
| avg_hold_time_bars | 2.6856 |
| exposure | 0.2448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
