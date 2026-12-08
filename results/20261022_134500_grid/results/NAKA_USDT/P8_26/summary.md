# EMA Hourly Continuation — NAKA/USDT P8_26

**Symbol:** NAKA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 720 |
| net_profit_factor | 0.3732 |
| net_win_rate | 0.4125 |
| gross_profit_factor | 0.7680 |
| gross_win_rate | 0.4569 |
| sharpe_ratio | -10.8343 |
| sortino_ratio | -5.4863 |
| max_drawdown | 0.9814 |
| cagr | -0.9452 |
| net_avg_win | 19.6698 |
| net_avg_loss | -37.0091 |
| avg_hold_time_bars | 4.8069 |
| exposure | 0.2884 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
