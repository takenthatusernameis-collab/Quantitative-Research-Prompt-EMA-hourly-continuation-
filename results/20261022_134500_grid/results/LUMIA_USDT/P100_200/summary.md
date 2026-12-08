# EMA Hourly Continuation — LUMIA/USDT P100_200

**Symbol:** LUMIA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 200 |
| net_profit_factor | 0.6629 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0152 |
| gross_win_rate | 0.5100 |
| sharpe_ratio | -2.2085 |
| sortino_ratio | -0.5971 |
| max_drawdown | 0.3698 |
| cagr | -0.2465 |
| net_avg_win | 63.6102 |
| net_avg_loss | -95.9589 |
| avg_hold_time_bars | 13.3850 |
| exposure | 0.2213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
