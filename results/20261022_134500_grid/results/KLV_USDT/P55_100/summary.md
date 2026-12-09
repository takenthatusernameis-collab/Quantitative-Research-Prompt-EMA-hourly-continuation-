# EMA Hourly Continuation — KLV/USDT P55_100

**Symbol:** KLV/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.3758 |
| net_win_rate | 0.4135 |
| gross_profit_factor | 0.7258 |
| gross_win_rate | 0.4211 |
| sharpe_ratio | -6.2883 |
| sortino_ratio | -1.9602 |
| max_drawdown | 0.7526 |
| cagr | -0.6241 |
| net_avg_win | 40.3970 |
| net_avg_loss | -75.8032 |
| avg_hold_time_bars | 11.5338 |
| exposure | 0.2557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
