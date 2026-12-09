# EMA Hourly Continuation — OVR/USDT P26_34

**Symbol:** OVR/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 361 |
| net_profit_factor | 0.1351 |
| net_win_rate | 0.3158 |
| gross_profit_factor | 0.4779 |
| gross_win_rate | 0.3850 |
| sharpe_ratio | -12.4705 |
| sortino_ratio | -4.8685 |
| max_drawdown | 0.9752 |
| cagr | -0.9327 |
| net_avg_win | 13.3634 |
| net_avg_loss | -45.6492 |
| avg_hold_time_bars | 3.4792 |
| exposure | 0.1047 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
