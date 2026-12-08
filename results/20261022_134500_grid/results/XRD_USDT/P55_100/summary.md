# EMA Hourly Continuation — XRD/USDT P55_100

**Symbol:** XRD/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.3395 |
| net_win_rate | 0.3925 |
| gross_profit_factor | 0.6127 |
| gross_win_rate | 0.3959 |
| sharpe_ratio | -6.6170 |
| sortino_ratio | -2.1241 |
| max_drawdown | 0.7981 |
| cagr | -0.6691 |
| net_avg_win | 34.8681 |
| net_avg_loss | -66.3561 |
| avg_hold_time_bars | 7.3788 |
| exposure | 0.1802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
