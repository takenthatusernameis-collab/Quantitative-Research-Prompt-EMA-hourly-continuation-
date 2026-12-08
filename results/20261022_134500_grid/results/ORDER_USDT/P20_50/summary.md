# EMA Hourly Continuation — ORDER/USDT P20_50

**Symbol:** ORDER/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 505 |
| net_profit_factor | 0.5130 |
| net_win_rate | 0.4436 |
| gross_profit_factor | 0.8769 |
| gross_win_rate | 0.4653 |
| sharpe_ratio | -6.6818 |
| sortino_ratio | -2.8686 |
| max_drawdown | 0.8543 |
| cagr | -0.7495 |
| net_avg_win | 39.9598 |
| net_avg_loss | -62.0976 |
| avg_hold_time_bars | 5.7327 |
| exposure | 0.2412 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
