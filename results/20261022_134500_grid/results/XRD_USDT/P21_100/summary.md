# EMA Hourly Continuation — XRD/USDT P21_100

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.3531 |
| net_win_rate | 0.3852 |
| gross_profit_factor | 0.5536 |
| gross_win_rate | 0.3852 |
| sharpe_ratio | -6.8032 |
| sortino_ratio | -2.4425 |
| max_drawdown | 0.8192 |
| cagr | -0.7073 |
| net_avg_win | 31.5161 |
| net_avg_loss | -55.9369 |
| avg_hold_time_bars | 15.7240 |
| exposure | 0.4796 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
