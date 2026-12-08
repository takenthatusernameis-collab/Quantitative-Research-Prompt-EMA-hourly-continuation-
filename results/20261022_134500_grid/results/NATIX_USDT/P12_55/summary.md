# EMA Hourly Continuation — NATIX/USDT P12_55

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 542 |
| net_profit_factor | 0.3703 |
| net_win_rate | 0.3745 |
| gross_profit_factor | 0.6681 |
| gross_win_rate | 0.3782 |
| sharpe_ratio | -9.2297 |
| sortino_ratio | -4.0753 |
| max_drawdown | 0.9378 |
| cagr | -0.8674 |
| net_avg_win | 27.1442 |
| net_avg_loss | -43.8994 |
| avg_hold_time_bars | 8.0018 |
| exposure | 0.3614 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
