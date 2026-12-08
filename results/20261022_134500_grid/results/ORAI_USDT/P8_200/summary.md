# EMA Hourly Continuation — ORAI/USDT P8_200

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.9551 |
| net_win_rate | 0.5458 |
| gross_profit_factor | 1.1950 |
| gross_win_rate | 0.5458 |
| sharpe_ratio | -0.2722 |
| sortino_ratio | -0.0891 |
| max_drawdown | 0.1925 |
| cagr | -0.0491 |
| net_avg_win | 91.5044 |
| net_avg_loss | -115.1168 |
| avg_hold_time_bars | 30.4472 |
| exposure | 0.7206 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
