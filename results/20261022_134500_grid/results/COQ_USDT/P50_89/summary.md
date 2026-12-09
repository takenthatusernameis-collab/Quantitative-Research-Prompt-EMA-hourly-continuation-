# EMA Hourly Continuation — COQ/USDT P50_89

**Symbol:** COQ/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 433 |
| net_profit_factor | 0.4002 |
| net_win_rate | 0.3395 |
| gross_profit_factor | 0.6362 |
| gross_win_rate | 0.3418 |
| sharpe_ratio | -9.3528 |
| sortino_ratio | -3.7428 |
| max_drawdown | 0.9182 |
| cagr | -0.8374 |
| net_avg_win | 41.6248 |
| net_avg_loss | -53.4557 |
| avg_hold_time_bars | 3.4457 |
| exposure | 0.1243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
