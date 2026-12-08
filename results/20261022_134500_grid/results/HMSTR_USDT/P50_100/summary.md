# EMA Hourly Continuation — HMSTR/USDT P50_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.4705 |
| net_win_rate | 0.4567 |
| gross_profit_factor | 0.8606 |
| gross_win_rate | 0.4672 |
| sharpe_ratio | -6.0538 |
| sortino_ratio | -2.2466 |
| max_drawdown | 0.7993 |
| cagr | -0.6733 |
| net_avg_win | 40.0389 |
| net_avg_loss | -71.5298 |
| avg_hold_time_bars | 5.5144 |
| exposure | 0.1751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
