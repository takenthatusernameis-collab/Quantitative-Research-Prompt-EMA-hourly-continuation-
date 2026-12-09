# EMA Hourly Continuation — ZEUS/USDT P12_144

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 339 |
| net_profit_factor | 0.5297 |
| net_win_rate | 0.3923 |
| gross_profit_factor | 0.7245 |
| gross_win_rate | 0.3982 |
| sharpe_ratio | -5.5636 |
| sortino_ratio | -1.9343 |
| max_drawdown | 0.7235 |
| cagr | -0.6054 |
| net_avg_win | 60.9855 |
| net_avg_loss | -74.3344 |
| avg_hold_time_bars | 25.7817 |
| exposure | 0.7283 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
