# EMA Hourly Continuation — GRASS/USDT P21_26

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 687 |
| net_profit_factor | 0.3372 |
| net_win_rate | 0.4061 |
| gross_profit_factor | 0.9222 |
| gross_win_rate | 0.4483 |
| sharpe_ratio | -11.4724 |
| sortino_ratio | -5.8318 |
| max_drawdown | 0.9816 |
| cagr | -0.9450 |
| net_avg_win | 17.8949 |
| net_avg_loss | -36.2855 |
| avg_hold_time_bars | 2.1295 |
| exposure | 0.1219 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
