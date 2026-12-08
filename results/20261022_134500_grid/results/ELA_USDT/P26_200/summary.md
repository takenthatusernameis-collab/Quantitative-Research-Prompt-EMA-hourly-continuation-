# EMA Hourly Continuation — ELA/USDT P26_200

**Symbol:** ELA/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.4633 |
| net_win_rate | 0.3979 |
| gross_profit_factor | 0.6805 |
| gross_win_rate | 0.4049 |
| sharpe_ratio | -5.1413 |
| sortino_ratio | -1.6470 |
| max_drawdown | 0.6654 |
| cagr | -0.5446 |
| net_avg_win | 50.3760 |
| net_avg_loss | -71.8578 |
| avg_hold_time_bars | 22.5599 |
| exposure | 0.5339 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
