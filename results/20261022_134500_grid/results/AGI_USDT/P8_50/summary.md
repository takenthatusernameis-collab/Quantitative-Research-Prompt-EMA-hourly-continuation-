# EMA Hourly Continuation — AGI/USDT P8_50

**Symbol:** AGI/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 494 |
| net_profit_factor | 0.5127 |
| net_win_rate | 0.4474 |
| gross_profit_factor | 0.8912 |
| gross_win_rate | 0.4696 |
| sharpe_ratio | -5.7431 |
| sortino_ratio | -2.4212 |
| max_drawdown | 0.8040 |
| cagr | -0.6894 |
| net_avg_win | 38.0103 |
| net_avg_loss | -60.0156 |
| avg_hold_time_bars | 12.0081 |
| exposure | 0.4943 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
