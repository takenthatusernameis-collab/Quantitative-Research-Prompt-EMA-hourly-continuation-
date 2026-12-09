# EMA Hourly Continuation — SWELL/USDT P26_89

**Symbol:** SWELL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 438 |
| net_profit_factor | 0.5367 |
| net_win_rate | 0.4292 |
| gross_profit_factor | 0.8140 |
| gross_win_rate | 0.4361 |
| sharpe_ratio | -6.0441 |
| sortino_ratio | -2.4041 |
| max_drawdown | 0.8117 |
| cagr | -0.6871 |
| net_avg_win | 49.0803 |
| net_avg_loss | -68.7646 |
| avg_hold_time_bars | 8.3539 |
| exposure | 0.3049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
