# EMA Hourly Continuation — OVR/USDT P12_20

**Symbol:** OVR/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 593 |
| net_profit_factor | 0.1211 |
| net_win_rate | 0.2934 |
| gross_profit_factor | 0.3855 |
| gross_win_rate | 0.3457 |
| sharpe_ratio | -16.3731 |
| sortino_ratio | -8.0940 |
| max_drawdown | 0.9978 |
| cagr | -0.9883 |
| net_avg_win | 7.9017 |
| net_avg_loss | -27.0940 |
| avg_hold_time_bars | 3.7352 |
| exposure | 0.1846 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
