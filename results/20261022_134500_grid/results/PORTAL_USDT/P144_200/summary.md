# EMA Hourly Continuation — PORTAL/USDT P144_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.5539 |
| net_win_rate | 0.4694 |
| gross_profit_factor | 0.9266 |
| gross_win_rate | 0.4776 |
| sharpe_ratio | -3.8758 |
| sortino_ratio | -1.1594 |
| max_drawdown | 0.5544 |
| cagr | -0.4286 |
| net_avg_win | 57.8128 |
| net_avg_loss | -92.3309 |
| avg_hold_time_bars | 5.1633 |
| exposure | 0.1054 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
