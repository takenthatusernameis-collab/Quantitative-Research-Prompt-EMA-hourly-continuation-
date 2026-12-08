# EMA Hourly Continuation — WELL/USDT P21_100

**Symbol:** WELL/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 318 |
| net_profit_factor | 0.6174 |
| net_win_rate | 0.4528 |
| gross_profit_factor | 0.9009 |
| gross_win_rate | 0.4591 |
| sharpe_ratio | -4.1357 |
| sortino_ratio | -1.4127 |
| max_drawdown | 0.6233 |
| cagr | -0.4901 |
| net_avg_win | 67.5214 |
| net_avg_loss | -90.5092 |
| avg_hold_time_bars | 16.2799 |
| exposure | 0.4314 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
