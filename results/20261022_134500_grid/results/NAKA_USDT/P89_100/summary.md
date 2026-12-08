# EMA Hourly Continuation — NAKA/USDT P89_100

**Symbol:** NAKA/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.2871 |
| net_win_rate | 0.3477 |
| gross_profit_factor | 0.7587 |
| gross_win_rate | 0.3978 |
| sharpe_ratio | -9.5623 |
| sortino_ratio | -3.1300 |
| max_drawdown | 0.9095 |
| cagr | -0.8259 |
| net_avg_win | 37.7263 |
| net_avg_loss | -70.0404 |
| avg_hold_time_bars | 3.1971 |
| exposure | 0.0743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
