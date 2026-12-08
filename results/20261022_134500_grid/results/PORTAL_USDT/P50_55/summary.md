# EMA Hourly Continuation — PORTAL/USDT P50_55

**Symbol:** PORTAL/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.2622 |
| net_win_rate | 0.3703 |
| gross_profit_factor | 0.7413 |
| gross_win_rate | 0.4248 |
| sharpe_ratio | -12.1698 |
| sortino_ratio | -5.5092 |
| max_drawdown | 0.9819 |
| cagr | -0.9458 |
| net_avg_win | 17.7066 |
| net_avg_loss | -39.7132 |
| avg_hold_time_bars | 2.3289 |
| exposure | 0.1032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
