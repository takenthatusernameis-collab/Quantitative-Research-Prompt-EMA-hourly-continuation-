# EMA Hourly Continuation — PNUT/USDT P144_200

**Symbol:** PNUT/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.4643 |
| net_win_rate | 0.4378 |
| gross_profit_factor | 0.8143 |
| gross_win_rate | 0.4498 |
| sharpe_ratio | -5.0259 |
| sortino_ratio | -1.5252 |
| max_drawdown | 0.6448 |
| cagr | -0.5184 |
| net_avg_win | 50.5261 |
| net_avg_loss | -84.7249 |
| avg_hold_time_bars | 4.8956 |
| exposure | 0.1008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
