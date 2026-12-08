# EMA Hourly Continuation — NPC/USDT P20_200

**Symbol:** NPC/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 247 |
| net_profit_factor | 0.6928 |
| net_win_rate | 0.4777 |
| gross_profit_factor | 0.9323 |
| gross_win_rate | 0.4858 |
| sharpe_ratio | -2.3610 |
| sortino_ratio | -0.7088 |
| max_drawdown | 0.3888 |
| cagr | -0.2848 |
| net_avg_win | 70.3568 |
| net_avg_loss | -92.8976 |
| avg_hold_time_bars | 26.7652 |
| exposure | 0.5509 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
