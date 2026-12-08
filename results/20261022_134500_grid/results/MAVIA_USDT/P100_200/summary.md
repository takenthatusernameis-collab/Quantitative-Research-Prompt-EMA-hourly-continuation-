# EMA Hourly Continuation — MAVIA/USDT P100_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.5142 |
| net_win_rate | 0.4430 |
| gross_profit_factor | 0.8325 |
| gross_win_rate | 0.4557 |
| sharpe_ratio | -4.1102 |
| sortino_ratio | -1.2033 |
| max_drawdown | 0.5449 |
| cagr | -0.4371 |
| net_avg_win | 54.9200 |
| net_avg_loss | -84.9644 |
| avg_hold_time_bars | 8.3544 |
| exposure | 0.1650 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
