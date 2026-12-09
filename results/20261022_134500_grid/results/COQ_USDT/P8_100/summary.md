# EMA Hourly Continuation — COQ/USDT P8_100

**Symbol:** COQ/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 498 |
| net_profit_factor | 0.5136 |
| net_win_rate | 0.3936 |
| gross_profit_factor | 0.7097 |
| gross_win_rate | 0.3936 |
| sharpe_ratio | -7.0969 |
| sortino_ratio | -3.0095 |
| max_drawdown | 0.8631 |
| cagr | -0.7642 |
| net_avg_win | 46.4218 |
| net_avg_loss | -58.6640 |
| avg_hold_time_bars | 15.2149 |
| exposure | 0.6314 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
