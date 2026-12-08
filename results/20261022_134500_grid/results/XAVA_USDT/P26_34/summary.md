# EMA Hourly Continuation — XAVA/USDT P26_34

**Symbol:** XAVA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 483 |
| net_profit_factor | 0.0634 |
| net_win_rate | 0.1884 |
| gross_profit_factor | 0.4818 |
| gross_win_rate | 0.2961 |
| sharpe_ratio | -18.1669 |
| sortino_ratio | -8.8270 |
| max_drawdown | 0.9989 |
| cagr | -0.9930 |
| net_avg_win | 7.4305 |
| net_avg_loss | -27.2064 |
| avg_hold_time_bars | 3.4451 |
| exposure | 0.1387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
