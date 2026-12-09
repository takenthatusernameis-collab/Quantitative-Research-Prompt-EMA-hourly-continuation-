# EMA Hourly Continuation — TOKEN/USDT P26_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.6547 |
| net_win_rate | 0.4762 |
| gross_profit_factor | 0.9210 |
| gross_win_rate | 0.4762 |
| sharpe_ratio | -2.6009 |
| sortino_ratio | -0.7205 |
| max_drawdown | 0.4354 |
| cagr | -0.2898 |
| net_avg_win | 70.9552 |
| net_avg_loss | -98.5261 |
| avg_hold_time_bars | 33.0524 |
| exposure | 0.5784 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
