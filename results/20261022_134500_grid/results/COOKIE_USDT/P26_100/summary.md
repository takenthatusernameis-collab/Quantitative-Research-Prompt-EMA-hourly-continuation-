# EMA Hourly Continuation — COOKIE/USDT P26_100

**Symbol:** COOKIE/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.5364 |
| net_win_rate | 0.4329 |
| gross_profit_factor | 0.7915 |
| gross_win_rate | 0.4329 |
| sharpe_ratio | -5.3094 |
| sortino_ratio | -1.9350 |
| max_drawdown | 0.7196 |
| cagr | -0.6005 |
| net_avg_win | 52.3910 |
| net_avg_loss | -74.5514 |
| avg_hold_time_bars | 11.1863 |
| exposure | 0.3402 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
