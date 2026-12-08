# EMA Hourly Continuation — ORDER/USDT P20_100

**Symbol:** ORDER/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.6171 |
| net_win_rate | 0.4675 |
| gross_profit_factor | 0.9013 |
| gross_win_rate | 0.4740 |
| sharpe_ratio | -3.5551 |
| sortino_ratio | -1.1925 |
| max_drawdown | 0.5471 |
| cagr | -0.4296 |
| net_avg_win | 60.0573 |
| net_avg_loss | -85.4514 |
| avg_hold_time_bars | 17.7208 |
| exposure | 0.4548 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
