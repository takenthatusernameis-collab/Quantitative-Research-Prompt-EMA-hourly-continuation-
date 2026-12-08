# EMA Hourly Continuation — PORTAL/USDT P8_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.7113 |
| net_win_rate | 0.4816 |
| gross_profit_factor | 0.9166 |
| gross_win_rate | 0.4816 |
| sharpe_ratio | -2.1693 |
| sortino_ratio | -0.6534 |
| max_drawdown | 0.3556 |
| cagr | -0.2616 |
| net_avg_win | 70.9715 |
| net_avg_loss | -92.7043 |
| avg_hold_time_bars | 38.3592 |
| exposure | 0.7832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
