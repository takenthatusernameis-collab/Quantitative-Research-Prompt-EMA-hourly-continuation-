# EMA Hourly Continuation — POLS/USDT P50_144

**Symbol:** POLS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.3679 |
| net_win_rate | 0.3542 |
| gross_profit_factor | 0.5950 |
| gross_win_rate | 0.3620 |
| sharpe_ratio | -8.3791 |
| sortino_ratio | -3.1330 |
| max_drawdown | 0.8845 |
| cagr | -0.7848 |
| net_avg_win | 37.5863 |
| net_avg_loss | -56.0184 |
| avg_hold_time_bars | 10.2891 |
| exposure | 0.3292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
