# EMA Hourly Continuation — BRISE/USDT P100_144

**Symbol:** BRISE/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 289 |
| net_profit_factor | 0.2281 |
| net_win_rate | 0.2630 |
| gross_profit_factor | 0.3803 |
| gross_win_rate | 0.2630 |
| sharpe_ratio | -9.9240 |
| sortino_ratio | -3.3220 |
| max_drawdown | 0.8860 |
| cagr | -0.7939 |
| net_avg_win | 34.4211 |
| net_avg_loss | -53.8339 |
| avg_hold_time_bars | 3.1661 |
| exposure | 0.0762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
