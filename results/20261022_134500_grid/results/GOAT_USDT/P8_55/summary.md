# EMA Hourly Continuation — GOAT/USDT P8_55

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.4440 |
| net_win_rate | 0.4332 |
| gross_profit_factor | 0.7245 |
| gross_win_rate | 0.4484 |
| sharpe_ratio | -7.4310 |
| sortino_ratio | -3.4182 |
| max_drawdown | 0.9053 |
| cagr | -0.8111 |
| net_avg_win | 28.0706 |
| net_avg_loss | -48.3132 |
| avg_hold_time_bars | 10.3384 |
| exposure | 0.5050 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
