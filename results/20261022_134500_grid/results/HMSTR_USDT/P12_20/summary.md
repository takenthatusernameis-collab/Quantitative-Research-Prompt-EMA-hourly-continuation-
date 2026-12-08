# EMA Hourly Continuation — HMSTR/USDT P12_20

**Symbol:** HMSTR/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 887 |
| net_profit_factor | 0.2360 |
| net_win_rate | 0.3630 |
| gross_profit_factor | 0.6615 |
| gross_win_rate | 0.3856 |
| sharpe_ratio | -16.6821 |
| sortino_ratio | -9.6849 |
| max_drawdown | 0.9992 |
| cagr | -0.9943 |
| net_avg_win | 9.5831 |
| net_avg_loss | -23.1458 |
| avg_hold_time_bars | 2.1409 |
| exposure | 0.1583 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
