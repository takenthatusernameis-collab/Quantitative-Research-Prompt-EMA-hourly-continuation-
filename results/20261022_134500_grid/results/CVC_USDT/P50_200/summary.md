# EMA Hourly Continuation — CVC/USDT P50_200

**Symbol:** CVC/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 179 |
| net_profit_factor | 0.7577 |
| net_win_rate | 0.5307 |
| gross_profit_factor | 1.1310 |
| gross_win_rate | 0.5363 |
| sharpe_ratio | -1.4849 |
| sortino_ratio | -0.3845 |
| max_drawdown | 0.2823 |
| cagr | -0.1656 |
| net_avg_win | 72.2785 |
| net_avg_loss | -107.8895 |
| avg_hold_time_bars | 26.4637 |
| exposure | 0.3947 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
