# EMA Hourly Continuation — PEAQ/USDT P12_200

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.9468 |
| net_win_rate | 0.5471 |
| gross_profit_factor | 1.1951 |
| gross_win_rate | 0.5471 |
| sharpe_ratio | -0.2839 |
| sortino_ratio | -0.0821 |
| max_drawdown | 0.2066 |
| cagr | -0.0442 |
| net_avg_win | 87.5853 |
| net_avg_loss | -111.7450 |
| avg_hold_time_bars | 38.6861 |
| exposure | 0.7189 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
