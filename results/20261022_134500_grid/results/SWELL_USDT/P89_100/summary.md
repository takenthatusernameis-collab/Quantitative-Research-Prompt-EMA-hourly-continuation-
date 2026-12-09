# EMA Hourly Continuation — SWELL/USDT P89_100

**Symbol:** SWELL/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.2750 |
| net_win_rate | 0.3395 |
| gross_profit_factor | 0.7042 |
| gross_win_rate | 0.3740 |
| sharpe_ratio | -10.5885 |
| sortino_ratio | -4.0128 |
| max_drawdown | 0.9461 |
| cagr | -0.8780 |
| net_avg_win | 27.9666 |
| net_avg_loss | -52.2870 |
| avg_hold_time_bars | 3.2653 |
| exposure | 0.1026 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
