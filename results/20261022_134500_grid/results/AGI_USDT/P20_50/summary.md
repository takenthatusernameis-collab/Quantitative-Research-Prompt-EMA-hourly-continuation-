# EMA Hourly Continuation — AGI/USDT P20_50

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.4168 |
| net_win_rate | 0.4127 |
| gross_profit_factor | 0.7307 |
| gross_win_rate | 0.4175 |
| sharpe_ratio | -7.1198 |
| sortino_ratio | -2.7878 |
| max_drawdown | 0.8446 |
| cagr | -0.7428 |
| net_avg_win | 34.4862 |
| net_avg_loss | -58.1465 |
| avg_hold_time_bars | 8.3113 |
| exposure | 0.2937 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
