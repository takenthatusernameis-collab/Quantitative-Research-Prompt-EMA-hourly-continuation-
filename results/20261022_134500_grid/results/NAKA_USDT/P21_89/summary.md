# EMA Hourly Continuation — NAKA/USDT P21_89

**Symbol:** NAKA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 331 |
| net_profit_factor | 0.5380 |
| net_win_rate | 0.4350 |
| gross_profit_factor | 0.8717 |
| gross_win_rate | 0.4471 |
| sharpe_ratio | -5.5750 |
| sortino_ratio | -1.8971 |
| max_drawdown | 0.7521 |
| cagr | -0.6234 |
| net_avg_win | 59.6382 |
| net_avg_loss | -85.3654 |
| avg_hold_time_bars | 15.3746 |
| exposure | 0.4241 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
