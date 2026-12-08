# EMA Hourly Continuation — MORPHO/USDT P20_26

**Symbol:** MORPHO/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 674 |
| net_profit_factor | 0.2751 |
| net_win_rate | 0.3694 |
| gross_profit_factor | 0.8732 |
| gross_win_rate | 0.4273 |
| sharpe_ratio | -14.5195 |
| sortino_ratio | -7.4262 |
| max_drawdown | 0.9957 |
| cagr | -0.9811 |
| net_avg_win | 15.1739 |
| net_avg_loss | -32.3171 |
| avg_hold_time_bars | 1.8576 |
| exposure | 0.1043 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
