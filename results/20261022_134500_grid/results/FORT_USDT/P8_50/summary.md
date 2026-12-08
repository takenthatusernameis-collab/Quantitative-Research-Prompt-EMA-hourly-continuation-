# EMA Hourly Continuation — FORT/USDT P8_50

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.4265 |
| net_win_rate | 0.3891 |
| gross_profit_factor | 0.7280 |
| gross_win_rate | 0.4098 |
| sharpe_ratio | -7.8957 |
| sortino_ratio | -3.4612 |
| max_drawdown | 0.8982 |
| cagr | -0.8063 |
| net_avg_win | 32.2074 |
| net_avg_loss | -48.0924 |
| avg_hold_time_bars | 9.7274 |
| exposure | 0.4278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
