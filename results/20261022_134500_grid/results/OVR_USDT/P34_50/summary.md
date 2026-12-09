# EMA Hourly Continuation — OVR/USDT P34_50

**Symbol:** OVR/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.2538 |
| net_win_rate | 0.3750 |
| gross_profit_factor | 0.7007 |
| gross_win_rate | 0.4455 |
| sharpe_ratio | -8.6998 |
| sortino_ratio | -3.0212 |
| max_drawdown | 0.8776 |
| cagr | -0.7842 |
| net_avg_win | 25.5162 |
| net_avg_loss | -60.3156 |
| avg_hold_time_bars | 4.2212 |
| exposure | 0.1098 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
