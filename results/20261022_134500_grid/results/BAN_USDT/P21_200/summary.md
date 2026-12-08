# EMA Hourly Continuation — BAN/USDT P21_200

**Symbol:** BAN/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 125 |
| net_profit_factor | 0.5015 |
| net_win_rate | 0.4240 |
| gross_profit_factor | 0.7827 |
| gross_win_rate | 0.4480 |
| sharpe_ratio | -3.0584 |
| sortino_ratio | -0.6523 |
| max_drawdown | 0.3668 |
| cagr | -0.2635 |
| net_avg_win | 64.9663 |
| net_avg_loss | -95.3611 |
| avg_hold_time_bars | 77.9200 |
| exposure | 0.8117 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
