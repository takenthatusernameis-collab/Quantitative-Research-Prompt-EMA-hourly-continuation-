# EMA Hourly Continuation — F/USDT P100_200

**Symbol:** F/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.5967 |
| net_win_rate | 0.4698 |
| gross_profit_factor | 0.9245 |
| gross_win_rate | 0.4741 |
| sharpe_ratio | -3.3994 |
| sortino_ratio | -0.9893 |
| max_drawdown | 0.4754 |
| cagr | -0.3729 |
| net_avg_win | 64.1135 |
| net_avg_loss | -95.2141 |
| avg_hold_time_bars | 8.0991 |
| exposure | 0.1566 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
