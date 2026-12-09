# EMA Hourly Continuation — OVR/USDT P50_100

**Symbol:** OVR/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.4426 |
| net_win_rate | 0.4521 |
| gross_profit_factor | 0.8870 |
| gross_win_rate | 0.4795 |
| sharpe_ratio | -4.7349 |
| sortino_ratio | -1.3538 |
| max_drawdown | 0.5933 |
| cagr | -0.4787 |
| net_avg_win | 47.3426 |
| net_avg_loss | -88.2450 |
| avg_hold_time_bars | 7.1416 |
| exposure | 0.1303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
