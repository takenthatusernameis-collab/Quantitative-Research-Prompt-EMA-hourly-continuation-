# EMA Hourly Continuation — CVC/USDT P8_50

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 389 |
| net_profit_factor | 0.5849 |
| net_win_rate | 0.4961 |
| gross_profit_factor | 0.9900 |
| gross_win_rate | 0.5064 |
| sharpe_ratio | -4.0257 |
| sortino_ratio | -1.5207 |
| max_drawdown | 0.6504 |
| cagr | -0.5142 |
| net_avg_win | 45.8442 |
| net_avg_loss | -77.1826 |
| avg_hold_time_bars | 15.3188 |
| exposure | 0.4966 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
