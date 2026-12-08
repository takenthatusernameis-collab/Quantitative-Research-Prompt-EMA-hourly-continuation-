# EMA Hourly Continuation — ADX/USDT P26_50

**Symbol:** ADX/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.3658 |
| net_win_rate | 0.4621 |
| gross_profit_factor | 0.9487 |
| gross_win_rate | 0.4963 |
| sharpe_ratio | -7.5964 |
| sortino_ratio | -2.9863 |
| max_drawdown | 0.8682 |
| cagr | -0.7676 |
| net_avg_win | 26.3874 |
| net_avg_loss | -61.9650 |
| avg_hold_time_bars | 4.6797 |
| exposure | 0.1595 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
