# EMA Hourly Continuation — ADX/USDT P21_100

**Symbol:** ADX/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.6443 |
| net_win_rate | 0.5290 |
| gross_profit_factor | 1.1421 |
| gross_win_rate | 0.5358 |
| sharpe_ratio | -3.0684 |
| sortino_ratio | -0.9875 |
| max_drawdown | 0.5089 |
| cagr | -0.3884 |
| net_avg_win | 57.2664 |
| net_avg_loss | -99.8349 |
| avg_hold_time_bars | 16.0239 |
| exposure | 0.3912 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
