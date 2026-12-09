# EMA Hourly Continuation — AVAIL/USDT P26_34

**Symbol:** AVAIL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 573 |
| net_profit_factor | 0.1800 |
| net_win_rate | 0.3368 |
| gross_profit_factor | 0.6237 |
| gross_win_rate | 0.4014 |
| sharpe_ratio | -14.5378 |
| sortino_ratio | -6.9398 |
| max_drawdown | 0.9940 |
| cagr | -0.9761 |
| net_avg_win | 11.3021 |
| net_avg_loss | -31.8983 |
| avg_hold_time_bars | 3.6457 |
| exposure | 0.1741 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
