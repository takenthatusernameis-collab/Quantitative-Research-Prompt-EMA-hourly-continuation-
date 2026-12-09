# EMA Hourly Continuation — BRISE/USDT P55_144

**Symbol:** BRISE/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.3236 |
| net_win_rate | 0.3021 |
| gross_profit_factor | 0.4792 |
| gross_win_rate | 0.3021 |
| sharpe_ratio | -9.3783 |
| sortino_ratio | -3.5004 |
| max_drawdown | 0.8984 |
| cagr | -0.8078 |
| net_avg_win | 37.9165 |
| net_avg_loss | -50.7291 |
| avg_hold_time_bars | 7.2086 |
| exposure | 0.2247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
