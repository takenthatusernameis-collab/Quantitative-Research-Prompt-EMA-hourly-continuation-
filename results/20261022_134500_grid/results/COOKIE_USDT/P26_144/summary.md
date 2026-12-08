# EMA Hourly Continuation — COOKIE/USDT P26_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.5969 |
| net_win_rate | 0.4436 |
| gross_profit_factor | 0.8651 |
| gross_win_rate | 0.4549 |
| sharpe_ratio | -3.8280 |
| sortino_ratio | -1.1857 |
| max_drawdown | 0.5500 |
| cagr | -0.4315 |
| net_avg_win | 67.6017 |
| net_avg_loss | -90.2939 |
| avg_hold_time_bars | 20.2293 |
| exposure | 0.4484 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
