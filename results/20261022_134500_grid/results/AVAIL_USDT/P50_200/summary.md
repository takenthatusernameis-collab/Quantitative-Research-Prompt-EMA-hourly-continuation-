# EMA Hourly Continuation — AVAIL/USDT P50_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.5242 |
| net_win_rate | 0.4356 |
| gross_profit_factor | 0.7170 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -3.4548 |
| sortino_ratio | -0.9925 |
| max_drawdown | 0.5123 |
| cagr | -0.3683 |
| net_avg_win | 52.4919 |
| net_avg_loss | -77.2754 |
| avg_hold_time_bars | 22.8044 |
| exposure | 0.4276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
