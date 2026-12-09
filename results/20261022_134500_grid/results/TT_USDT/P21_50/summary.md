# EMA Hourly Continuation — TT/USDT P21_50

**Symbol:** TT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1236 |
| net_profit_factor | 0.3052 |
| net_win_rate | 0.2848 |
| gross_profit_factor | 0.6086 |
| gross_win_rate | 0.2953 |
| sharpe_ratio | -15.0282 |
| sortino_ratio | -7.5180 |
| max_drawdown | 0.9999 |
| cagr | -0.9769 |
| net_avg_win | 12.4795 |
| net_avg_loss | -16.2806 |
| avg_hold_time_bars | 5.3576 |
| exposure | 0.2997 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
