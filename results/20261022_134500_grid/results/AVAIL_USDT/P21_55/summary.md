# EMA Hourly Continuation — AVAIL/USDT P21_55

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.3526 |
| net_win_rate | 0.3950 |
| gross_profit_factor | 0.7229 |
| gross_win_rate | 0.4217 |
| sharpe_ratio | -10.1633 |
| sortino_ratio | -4.6082 |
| max_drawdown | 0.9577 |
| cagr | -0.9006 |
| net_avg_win | 23.4919 |
| net_avg_loss | -43.5058 |
| avg_hold_time_bars | 5.2367 |
| exposure | 0.2452 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
