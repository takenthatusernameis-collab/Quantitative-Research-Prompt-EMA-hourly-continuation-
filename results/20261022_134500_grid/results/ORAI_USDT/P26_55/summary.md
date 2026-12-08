# EMA Hourly Continuation — ORAI/USDT P26_55

**Symbol:** ORAI/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.5876 |
| net_win_rate | 0.4507 |
| gross_profit_factor | 0.9300 |
| gross_win_rate | 0.4544 |
| sharpe_ratio | -6.0049 |
| sortino_ratio | -2.6622 |
| max_drawdown | 0.8339 |
| cagr | -0.7170 |
| net_avg_win | 48.4250 |
| net_avg_loss | -67.6078 |
| avg_hold_time_bars | 4.4600 |
| exposure | 0.1996 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
