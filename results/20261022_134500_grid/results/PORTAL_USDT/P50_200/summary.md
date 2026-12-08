# EMA Hourly Continuation — PORTAL/USDT P50_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 255 |
| net_profit_factor | 0.5774 |
| net_win_rate | 0.4549 |
| gross_profit_factor | 0.8196 |
| gross_win_rate | 0.4588 |
| sharpe_ratio | -3.4419 |
| sortino_ratio | -1.0463 |
| max_drawdown | 0.5080 |
| cagr | -0.3944 |
| net_avg_win | 58.5308 |
| net_avg_loss | -84.5915 |
| avg_hold_time_bars | 19.1843 |
| exposure | 0.4077 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
