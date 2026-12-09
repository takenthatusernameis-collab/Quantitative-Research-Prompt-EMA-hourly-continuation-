# EMA Hourly Continuation — KRL/USDT P26_200

**Symbol:** KRL/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 115 |
| net_profit_factor | 0.4998 |
| net_win_rate | 0.5043 |
| gross_profit_factor | 1.1396 |
| gross_win_rate | 0.5304 |
| sharpe_ratio | -2.9583 |
| sortino_ratio | -0.5861 |
| max_drawdown | 0.3824 |
| cagr | -0.2713 |
| net_avg_win | 60.5878 |
| net_avg_loss | -123.3575 |
| avg_hold_time_bars | 58.4696 |
| exposure | 0.5603 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
