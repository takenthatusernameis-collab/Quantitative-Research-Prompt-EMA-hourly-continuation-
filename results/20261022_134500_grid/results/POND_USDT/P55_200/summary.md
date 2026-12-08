# EMA Hourly Continuation — POND/USDT P55_200

**Symbol:** POND/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.6637 |
| net_win_rate | 0.4583 |
| gross_profit_factor | 0.9330 |
| gross_win_rate | 0.4697 |
| sharpe_ratio | -3.0944 |
| sortino_ratio | -0.9531 |
| max_drawdown | 0.5342 |
| cagr | -0.3655 |
| net_avg_win | 75.6156 |
| net_avg_loss | -96.4083 |
| avg_hold_time_bars | 18.3750 |
| exposure | 0.4042 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
