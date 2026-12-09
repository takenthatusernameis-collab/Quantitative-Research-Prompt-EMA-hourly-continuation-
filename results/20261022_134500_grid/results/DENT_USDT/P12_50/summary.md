# EMA Hourly Continuation — DENT/USDT P12_50

**Symbol:** DENT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 821 |
| net_profit_factor | 0.3836 |
| net_win_rate | 0.3362 |
| gross_profit_factor | 0.6107 |
| gross_win_rate | 0.3447 |
| sharpe_ratio | -12.6736 |
| sortino_ratio | -6.9180 |
| max_drawdown | 0.9903 |
| cagr | -0.9656 |
| net_avg_win | 22.3220 |
| net_avg_loss | -29.4715 |
| avg_hold_time_bars | 5.2290 |
| exposure | 0.3578 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
