# EMA Hourly Continuation — COOKIE/USDT P89_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.5852 |
| net_win_rate | 0.4716 |
| gross_profit_factor | 0.9938 |
| gross_win_rate | 0.4929 |
| sharpe_ratio | -3.8980 |
| sortino_ratio | -1.2504 |
| max_drawdown | 0.5652 |
| cagr | -0.4501 |
| net_avg_win | 59.3199 |
| net_avg_loss | -90.4763 |
| avg_hold_time_bars | 5.7979 |
| exposure | 0.1363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
