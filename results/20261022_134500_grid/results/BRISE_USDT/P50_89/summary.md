# EMA Hourly Continuation — BRISE/USDT P50_89

**Symbol:** BRISE/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 453 |
| net_profit_factor | 0.2757 |
| net_win_rate | 0.2870 |
| gross_profit_factor | 0.4776 |
| gross_win_rate | 0.2870 |
| sharpe_ratio | -11.5689 |
| sortino_ratio | -4.8063 |
| max_drawdown | 0.9560 |
| cagr | -0.8968 |
| net_avg_win | 27.9799 |
| net_avg_loss | -40.8419 |
| avg_hold_time_bars | 3.7174 |
| exposure | 0.1403 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
