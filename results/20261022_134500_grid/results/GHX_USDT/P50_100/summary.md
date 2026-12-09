# EMA Hourly Continuation — GHX/USDT P50_100

**Symbol:** GHX/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 371 |
| net_profit_factor | 0.2368 |
| net_win_rate | 0.3423 |
| gross_profit_factor | 0.4573 |
| gross_win_rate | 0.3531 |
| sharpe_ratio | -9.4865 |
| sortino_ratio | -3.5221 |
| max_drawdown | 0.9128 |
| cagr | -0.8300 |
| net_avg_win | 22.2753 |
| net_avg_loss | -48.9584 |
| avg_hold_time_bars | 6.1725 |
| exposure | 0.1908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
