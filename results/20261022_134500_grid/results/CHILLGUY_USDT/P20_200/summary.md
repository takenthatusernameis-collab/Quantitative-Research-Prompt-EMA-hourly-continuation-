# EMA Hourly Continuation — CHILLGUY/USDT P20_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 200 |
| net_profit_factor | 0.7180 |
| net_win_rate | 0.4700 |
| gross_profit_factor | 0.8997 |
| gross_win_rate | 0.4750 |
| sharpe_ratio | -1.9923 |
| sortino_ratio | -0.5399 |
| max_drawdown | 0.3110 |
| cagr | -0.2229 |
| net_avg_win | 79.1056 |
| net_avg_loss | -97.7081 |
| avg_hold_time_bars | 37.7400 |
| exposure | 0.6290 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
