# EMA Hourly Continuation — ALEPH/USDT P50_144

**Symbol:** ALEPH/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.5285 |
| net_win_rate | 0.4520 |
| gross_profit_factor | 0.8458 |
| gross_win_rate | 0.4626 |
| sharpe_ratio | -4.3812 |
| sortino_ratio | -1.3797 |
| max_drawdown | 0.6064 |
| cagr | -0.4916 |
| net_avg_win | 53.3126 |
| net_avg_loss | -83.1963 |
| avg_hold_time_bars | 10.3310 |
| exposure | 0.2419 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
