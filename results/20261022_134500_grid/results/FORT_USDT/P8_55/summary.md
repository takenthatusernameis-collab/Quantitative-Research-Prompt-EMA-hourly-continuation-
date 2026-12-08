# EMA Hourly Continuation — FORT/USDT P8_55

**Symbol:** FORT/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 531 |
| net_profit_factor | 0.4457 |
| net_win_rate | 0.4049 |
| gross_profit_factor | 0.7289 |
| gross_win_rate | 0.4143 |
| sharpe_ratio | -7.4503 |
| sortino_ratio | -3.2463 |
| max_drawdown | 0.8864 |
| cagr | -0.7889 |
| net_avg_win | 33.0378 |
| net_avg_loss | -50.4302 |
| avg_hold_time_bars | 9.7853 |
| exposure | 0.4295 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
