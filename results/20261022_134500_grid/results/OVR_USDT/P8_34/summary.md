# EMA Hourly Continuation — OVR/USDT P8_34

**Symbol:** OVR/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 511 |
| net_profit_factor | 0.2698 |
| net_win_rate | 0.3894 |
| gross_profit_factor | 0.5589 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -9.7635 |
| sortino_ratio | -4.2266 |
| max_drawdown | 0.9482 |
| cagr | -0.8845 |
| net_avg_win | 17.6017 |
| net_avg_loss | -41.6109 |
| avg_hold_time_bars | 9.3053 |
| exposure | 0.3962 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
