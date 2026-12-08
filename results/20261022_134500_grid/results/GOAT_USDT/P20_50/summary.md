# EMA Hourly Continuation — GOAT/USDT P20_50

**Symbol:** GOAT/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 552 |
| net_profit_factor | 0.4167 |
| net_win_rate | 0.4167 |
| gross_profit_factor | 0.7163 |
| gross_win_rate | 0.4293 |
| sharpe_ratio | -8.2806 |
| sortino_ratio | -3.6992 |
| max_drawdown | 0.9223 |
| cagr | -0.8361 |
| net_avg_win | 28.4995 |
| net_avg_loss | -48.8569 |
| avg_hold_time_bars | 5.3496 |
| exposure | 0.2441 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
