# EMA Hourly Continuation — WELL/USDT P89_100

**Symbol:** WELL/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.2419 |
| net_win_rate | 0.3193 |
| gross_profit_factor | 0.6505 |
| gross_win_rate | 0.3754 |
| sharpe_ratio | -9.5697 |
| sortino_ratio | -3.2055 |
| max_drawdown | 0.8957 |
| cagr | -0.8066 |
| net_avg_win | 31.3689 |
| net_avg_loss | -60.8304 |
| avg_hold_time_bars | 3.3579 |
| exposure | 0.0798 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
