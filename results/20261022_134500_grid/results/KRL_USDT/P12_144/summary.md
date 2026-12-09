# EMA Hourly Continuation — KRL/USDT P12_144

**Symbol:** KRL/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 180 |
| net_profit_factor | 0.3596 |
| net_win_rate | 0.4556 |
| gross_profit_factor | 0.9529 |
| gross_win_rate | 0.5056 |
| sharpe_ratio | -5.0539 |
| sortino_ratio | -1.2632 |
| max_drawdown | 0.6403 |
| cagr | -0.5009 |
| net_avg_win | 42.0414 |
| net_avg_loss | -97.8249 |
| avg_hold_time_bars | 43.9111 |
| exposure | 0.6587 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
