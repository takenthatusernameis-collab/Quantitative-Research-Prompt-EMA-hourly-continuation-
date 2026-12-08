# EMA Hourly Continuation — SYRUP/USDT P26_200

**Symbol:** SYRUP/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 167 |
| net_profit_factor | 0.7559 |
| net_win_rate | 0.4970 |
| gross_profit_factor | 0.9868 |
| gross_win_rate | 0.5030 |
| sharpe_ratio | -1.3904 |
| sortino_ratio | -0.3373 |
| max_drawdown | 0.2705 |
| cagr | -0.1521 |
| net_avg_win | 76.0455 |
| net_avg_loss | -99.4022 |
| avg_hold_time_bars | 45.7725 |
| exposure | 0.6318 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
