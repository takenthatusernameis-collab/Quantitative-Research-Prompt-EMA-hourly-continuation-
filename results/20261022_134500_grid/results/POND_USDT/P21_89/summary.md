# EMA Hourly Continuation — POND/USDT P21_89

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.4571 |
| net_win_rate | 0.3804 |
| gross_profit_factor | 0.7226 |
| gross_win_rate | 0.3918 |
| sharpe_ratio | -7.3007 |
| sortino_ratio | -2.9016 |
| max_drawdown | 0.8573 |
| cagr | -0.7539 |
| net_avg_win | 43.0222 |
| net_avg_loss | -57.7920 |
| avg_hold_time_bars | 11.5330 |
| exposure | 0.4219 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
