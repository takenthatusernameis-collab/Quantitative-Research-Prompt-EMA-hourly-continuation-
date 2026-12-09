# EMA Hourly Continuation — BRISE/USDT P12_50

**Symbol:** BRISE/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 799 |
| net_profit_factor | 0.3493 |
| net_win_rate | 0.3329 |
| gross_profit_factor | 0.5563 |
| gross_win_rate | 0.3329 |
| sharpe_ratio | -12.8557 |
| sortino_ratio | -7.0114 |
| max_drawdown | 0.9894 |
| cagr | -0.9635 |
| net_avg_win | 19.9641 |
| net_avg_loss | -28.5236 |
| avg_hold_time_bars | 4.9612 |
| exposure | 0.3303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
