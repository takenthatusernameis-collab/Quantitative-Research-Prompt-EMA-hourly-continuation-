# EMA Hourly Continuation — HEART/USDT P55_144

**Symbol:** HEART/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.6219 |
| net_win_rate | 0.4688 |
| gross_profit_factor | 0.9006 |
| gross_win_rate | 0.4792 |
| sharpe_ratio | -2.7982 |
| sortino_ratio | -0.7738 |
| max_drawdown | 0.6128 |
| cagr | -0.3066 |
| net_avg_win | 54.9513 |
| net_avg_loss | -77.9637 |
| avg_hold_time_bars | 13.8828 |
| exposure | 0.2423 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
