# EMA Hourly Continuation — STORJ/USDT P26_200

**Symbol:** STORJ/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.6315 |
| net_win_rate | 0.4843 |
| gross_profit_factor | 0.9633 |
| gross_win_rate | 0.4933 |
| sharpe_ratio | -2.6927 |
| sortino_ratio | -0.7614 |
| max_drawdown | 0.4572 |
| cagr | -0.3047 |
| net_avg_win | 62.2052 |
| net_avg_loss | -92.5131 |
| avg_hold_time_bars | 31.6233 |
| exposure | 0.5877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
