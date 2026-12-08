# EMA Hourly Continuation — FORT/USDT P21_50

**Symbol:** FORT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.4325 |
| net_win_rate | 0.4158 |
| gross_profit_factor | 0.8705 |
| gross_win_rate | 0.4449 |
| sharpe_ratio | -7.3177 |
| sortino_ratio | -3.0455 |
| max_drawdown | 0.8699 |
| cagr | -0.7706 |
| net_avg_win | 33.1113 |
| net_avg_loss | -54.4930 |
| avg_hold_time_bars | 6.1518 |
| exposure | 0.2446 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
