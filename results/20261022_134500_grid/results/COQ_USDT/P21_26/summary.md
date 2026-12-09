# EMA Hourly Continuation — COQ/USDT P21_26

**Symbol:** COQ/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 746 |
| net_profit_factor | 0.2490 |
| net_win_rate | 0.2788 |
| gross_profit_factor | 0.6132 |
| gross_win_rate | 0.2895 |
| sharpe_ratio | -17.5124 |
| sortino_ratio | -9.4713 |
| max_drawdown | 0.9988 |
| cagr | -0.9925 |
| net_avg_win | 15.9237 |
| net_avg_loss | -24.7209 |
| avg_hold_time_bars | 1.8727 |
| exposure | 0.1164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
