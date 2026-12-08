# EMA Hourly Continuation — XAVA/USDT P26_55

**Symbol:** XAVA/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.1875 |
| net_win_rate | 0.3375 |
| gross_profit_factor | 0.6564 |
| gross_win_rate | 0.3925 |
| sharpe_ratio | -11.8027 |
| sortino_ratio | -4.6582 |
| max_drawdown | 0.9705 |
| cagr | -0.9232 |
| net_avg_win | 16.5850 |
| net_avg_loss | -45.0632 |
| avg_hold_time_bars | 6.6425 |
| exposure | 0.2214 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
