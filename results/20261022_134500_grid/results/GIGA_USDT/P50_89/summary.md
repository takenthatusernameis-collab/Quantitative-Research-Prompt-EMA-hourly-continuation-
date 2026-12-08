# EMA Hourly Continuation — GIGA/USDT P50_89

**Symbol:** GIGA/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.4121 |
| net_win_rate | 0.3701 |
| gross_profit_factor | 0.6719 |
| gross_win_rate | 0.3780 |
| sharpe_ratio | -7.8659 |
| sortino_ratio | -2.9186 |
| max_drawdown | 0.8624 |
| cagr | -0.7590 |
| net_avg_win | 42.7420 |
| net_avg_loss | -60.9399 |
| avg_hold_time_bars | 4.9186 |
| exposure | 0.1549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
