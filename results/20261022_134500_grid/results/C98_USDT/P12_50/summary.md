# EMA Hourly Continuation — C98/USDT P12_50

**Symbol:** C98/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.5695 |
| net_win_rate | 0.4689 |
| gross_profit_factor | 0.9672 |
| gross_win_rate | 0.4922 |
| sharpe_ratio | -5.4793 |
| sortino_ratio | -2.3845 |
| max_drawdown | 0.7971 |
| cagr | -0.6762 |
| net_avg_win | 43.1748 |
| net_avg_loss | -66.9266 |
| avg_hold_time_bars | 9.7198 |
| exposure | 0.4163 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
