# EMA Hourly Continuation — CVC/USDT P34_89

**Symbol:** CVC/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.4489 |
| net_win_rate | 0.4539 |
| gross_profit_factor | 0.8123 |
| gross_win_rate | 0.4539 |
| sharpe_ratio | -5.4234 |
| sortino_ratio | -1.7726 |
| max_drawdown | 0.7224 |
| cagr | -0.5941 |
| net_avg_win | 41.8507 |
| net_avg_loss | -77.5104 |
| avg_hold_time_bars | 10.0263 |
| exposure | 0.2540 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
