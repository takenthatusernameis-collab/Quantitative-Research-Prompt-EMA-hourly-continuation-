# EMA Hourly Continuation — OVR/USDT P50_89

**Symbol:** OVR/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.4440 |
| net_win_rate | 0.4545 |
| gross_profit_factor | 0.9583 |
| gross_win_rate | 0.4935 |
| sharpe_ratio | -4.9207 |
| sortino_ratio | -1.4439 |
| max_drawdown | 0.6229 |
| cagr | -0.5041 |
| net_avg_win | 46.9510 |
| net_avg_loss | -88.1253 |
| avg_hold_time_bars | 5.8139 |
| exposure | 0.1119 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
