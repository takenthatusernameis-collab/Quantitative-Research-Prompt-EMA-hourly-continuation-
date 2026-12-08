# EMA Hourly Continuation — NATIX/USDT P12_20

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 754 |
| net_profit_factor | 0.1162 |
| net_win_rate | 0.2838 |
| gross_profit_factor | 0.4771 |
| gross_win_rate | 0.3223 |
| sharpe_ratio | -17.5329 |
| sortino_ratio | -9.4640 |
| max_drawdown | 0.9991 |
| cagr | -0.9940 |
| net_avg_win | 6.1404 |
| net_avg_loss | -20.9352 |
| avg_hold_time_bars | 2.9721 |
| exposure | 0.1867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
