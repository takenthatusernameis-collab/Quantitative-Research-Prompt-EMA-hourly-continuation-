# EMA Hourly Continuation — XRD/USDT P50_55

**Symbol:** XRD/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.1299 |
| net_win_rate | 0.2668 |
| gross_profit_factor | 0.4518 |
| gross_win_rate | 0.3192 |
| sharpe_ratio | -13.1361 |
| sortino_ratio | -5.2014 |
| max_drawdown | 0.9820 |
| cagr | -0.9450 |
| net_avg_win | 13.6872 |
| net_avg_loss | -38.3552 |
| avg_hold_time_bars | 3.2219 |
| exposure | 0.1077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
