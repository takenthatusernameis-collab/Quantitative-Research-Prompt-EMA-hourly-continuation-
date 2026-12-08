# EMA Hourly Continuation — GAS/USDT P89_100

**Symbol:** GAS/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.1998 |
| net_win_rate | 0.3342 |
| gross_profit_factor | 0.7131 |
| gross_win_rate | 0.4185 |
| sharpe_ratio | -11.7447 |
| sortino_ratio | -4.5473 |
| max_drawdown | 0.9662 |
| cagr | -0.9158 |
| net_avg_win | 19.6113 |
| net_avg_loss | -49.2844 |
| avg_hold_time_bars | 3.2364 |
| exposure | 0.0993 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
