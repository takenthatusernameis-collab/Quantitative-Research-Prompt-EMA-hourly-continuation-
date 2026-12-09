# EMA Hourly Continuation — DENT/USDT P50_200

**Symbol:** DENT/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.4947 |
| net_win_rate | 0.3938 |
| gross_profit_factor | 0.6963 |
| gross_win_rate | 0.4007 |
| sharpe_ratio | -5.3888 |
| sortino_ratio | -1.7386 |
| max_drawdown | 0.6975 |
| cagr | -0.5656 |
| net_avg_win | 57.9549 |
| net_avg_loss | -76.1195 |
| avg_hold_time_bars | 20.2123 |
| exposure | 0.4918 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
