# EMA Hourly Continuation — SD/USDT P50_100

**Symbol:** SD/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.3837 |
| net_win_rate | 0.3907 |
| gross_profit_factor | 0.6530 |
| gross_win_rate | 0.3994 |
| sharpe_ratio | -6.9084 |
| sortino_ratio | -2.4296 |
| max_drawdown | 0.8128 |
| cagr | -0.6914 |
| net_avg_win | 37.2918 |
| net_avg_loss | -62.3205 |
| avg_hold_time_bars | 7.7959 |
| exposure | 0.2210 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
