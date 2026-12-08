# EMA Hourly Continuation — FORT/USDT P8_100

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 460 |
| net_profit_factor | 0.4438 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.6838 |
| gross_win_rate | 0.4065 |
| sharpe_ratio | -6.6901 |
| sortino_ratio | -2.7126 |
| max_drawdown | 0.8363 |
| cagr | -0.7245 |
| net_avg_win | 36.0500 |
| net_avg_loss | -54.1555 |
| avg_hold_time_bars | 13.5696 |
| exposure | 0.5160 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
