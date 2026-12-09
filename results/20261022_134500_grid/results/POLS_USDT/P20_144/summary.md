# EMA Hourly Continuation — POLS/USDT P20_144

**Symbol:** POLS/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.3670 |
| net_win_rate | 0.3477 |
| gross_profit_factor | 0.5951 |
| gross_win_rate | 0.3621 |
| sharpe_ratio | -8.5012 |
| sortino_ratio | -3.3055 |
| max_drawdown | 0.8937 |
| cagr | -0.7990 |
| net_avg_win | 35.5494 |
| net_avg_loss | -51.6325 |
| avg_hold_time_bars | 15.7218 |
| exposure | 0.5463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
