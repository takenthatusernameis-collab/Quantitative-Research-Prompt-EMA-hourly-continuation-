# EMA Hourly Continuation — HEART/USDT P26_144

**Symbol:** HEART/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.5626 |
| net_win_rate | 0.4380 |
| gross_profit_factor | 0.8013 |
| gross_win_rate | 0.4501 |
| sharpe_ratio | -3.4414 |
| sortino_ratio | -0.9713 |
| max_drawdown | 0.7173 |
| cagr | -0.3768 |
| net_avg_win | 49.6612 |
| net_avg_loss | -68.7830 |
| avg_hold_time_bars | 22.8248 |
| exposure | 0.4264 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
