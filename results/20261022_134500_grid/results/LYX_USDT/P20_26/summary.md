# EMA Hourly Continuation — LYX/USDT P20_26

**Symbol:** LYX/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 776 |
| net_profit_factor | 0.2332 |
| net_win_rate | 0.2887 |
| gross_profit_factor | 0.5226 |
| gross_win_rate | 0.3209 |
| sharpe_ratio | -17.3432 |
| sortino_ratio | -9.4498 |
| max_drawdown | 0.9989 |
| cagr | -0.9930 |
| net_avg_win | 13.5625 |
| net_avg_loss | -23.5995 |
| avg_hold_time_bars | 2.2899 |
| exposure | 0.1481 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
