# EMA Hourly Continuation — COW/USDT P89_100

**Symbol:** COW/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.2800 |
| net_win_rate | 0.3746 |
| gross_profit_factor | 0.8490 |
| gross_win_rate | 0.4508 |
| sharpe_ratio | -8.4338 |
| sortino_ratio | -2.9388 |
| max_drawdown | 0.8634 |
| cagr | -0.7635 |
| net_avg_win | 28.4624 |
| net_avg_loss | -60.8772 |
| avg_hold_time_bars | 2.7429 |
| exposure | 0.0714 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
