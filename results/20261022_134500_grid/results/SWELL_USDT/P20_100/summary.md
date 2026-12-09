# EMA Hourly Continuation — SWELL/USDT P20_100

**Symbol:** SWELL/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.5706 |
| net_win_rate | 0.4341 |
| gross_profit_factor | 0.8310 |
| gross_win_rate | 0.4386 |
| sharpe_ratio | -5.5338 |
| sortino_ratio | -2.2098 |
| max_drawdown | 0.7991 |
| cagr | -0.6531 |
| net_avg_win | 53.2531 |
| net_avg_loss | -71.5918 |
| avg_hold_time_bars | 10.8091 |
| exposure | 0.3963 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
