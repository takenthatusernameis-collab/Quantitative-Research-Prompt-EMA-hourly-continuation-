# EMA Hourly Continuation — HEART/USDT P89_200

**Symbol:** HEART/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 272 |
| net_profit_factor | 0.5704 |
| net_win_rate | 0.4485 |
| gross_profit_factor | 0.7959 |
| gross_win_rate | 0.4522 |
| sharpe_ratio | -2.7046 |
| sortino_ratio | -0.6276 |
| max_drawdown | 0.5569 |
| cagr | -0.2575 |
| net_avg_win | 57.3153 |
| net_avg_loss | -81.7191 |
| avg_hold_time_bars | 18.5404 |
| exposure | 0.2292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
