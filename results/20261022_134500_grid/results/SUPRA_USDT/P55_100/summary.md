# EMA Hourly Continuation — SUPRA/USDT P55_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 433 |
| net_profit_factor | 0.4115 |
| net_win_rate | 0.3718 |
| gross_profit_factor | 0.6393 |
| gross_win_rate | 0.3788 |
| sharpe_ratio | -8.1489 |
| sortino_ratio | -3.2334 |
| max_drawdown | 0.8864 |
| cagr | -0.7943 |
| net_avg_win | 38.4476 |
| net_avg_loss | -55.3074 |
| avg_hold_time_bars | 4.1432 |
| exposure | 0.1495 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
