# EMA Hourly Continuation — XRD/USDT P26_100

**Symbol:** XRD/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.3249 |
| net_win_rate | 0.3778 |
| gross_profit_factor | 0.5269 |
| gross_win_rate | 0.3835 |
| sharpe_ratio | -6.9192 |
| sortino_ratio | -2.4353 |
| max_drawdown | 0.8202 |
| cagr | -0.7086 |
| net_avg_win | 29.4970 |
| net_avg_loss | -55.1432 |
| avg_hold_time_bars | 13.6534 |
| exposure | 0.4005 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
