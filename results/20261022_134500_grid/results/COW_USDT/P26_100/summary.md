# EMA Hourly Continuation — COW/USDT P26_100

**Symbol:** COW/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 320 |
| net_profit_factor | 0.5758 |
| net_win_rate | 0.4437 |
| gross_profit_factor | 0.8978 |
| gross_win_rate | 0.4688 |
| sharpe_ratio | -4.2206 |
| sortino_ratio | -1.4431 |
| max_drawdown | 0.6174 |
| cagr | -0.4927 |
| net_avg_win | 58.1393 |
| net_avg_loss | -80.5518 |
| avg_hold_time_bars | 14.2906 |
| exposure | 0.3780 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
