# EMA Hourly Continuation — FORT/USDT P20_50

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 485 |
| net_profit_factor | 0.4292 |
| net_win_rate | 0.4186 |
| gross_profit_factor | 0.8568 |
| gross_win_rate | 0.4433 |
| sharpe_ratio | -7.3026 |
| sortino_ratio | -3.0422 |
| max_drawdown | 0.8719 |
| cagr | -0.7731 |
| net_avg_win | 32.2629 |
| net_avg_loss | -54.1109 |
| avg_hold_time_bars | 6.2474 |
| exposure | 0.2505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
