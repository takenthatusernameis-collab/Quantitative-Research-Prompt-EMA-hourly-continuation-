# EMA Hourly Continuation — HMSTR/USDT P20_200

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.6520 |
| net_win_rate | 0.4872 |
| gross_profit_factor | 0.9795 |
| gross_win_rate | 0.4915 |
| sharpe_ratio | -2.8873 |
| sortino_ratio | -0.8397 |
| max_drawdown | 0.4439 |
| cagr | -0.3328 |
| net_avg_win | 69.9397 |
| net_avg_loss | -101.9070 |
| avg_hold_time_bars | 32.5299 |
| exposure | 0.6343 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
