# EMA Hourly Continuation — POLS/USDT P8_100

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 551 |
| net_profit_factor | 0.2900 |
| net_win_rate | 0.3230 |
| gross_profit_factor | 0.4728 |
| gross_win_rate | 0.3303 |
| sharpe_ratio | -10.9046 |
| sortino_ratio | -4.8750 |
| max_drawdown | 0.9625 |
| cagr | -0.9060 |
| net_avg_win | 22.0507 |
| net_avg_loss | -36.2818 |
| avg_hold_time_bars | 13.2142 |
| exposure | 0.6068 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
