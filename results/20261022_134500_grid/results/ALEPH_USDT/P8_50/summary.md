# EMA Hourly Continuation — ALEPH/USDT P8_50

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 526 |
| net_profit_factor | 0.4615 |
| net_win_rate | 0.4297 |
| gross_profit_factor | 0.7508 |
| gross_win_rate | 0.4468 |
| sharpe_ratio | -7.0293 |
| sortino_ratio | -3.0635 |
| max_drawdown | 0.8717 |
| cagr | -0.7728 |
| net_avg_win | 32.9438 |
| net_avg_loss | -53.7736 |
| avg_hold_time_bars | 9.1597 |
| exposure | 0.4015 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
