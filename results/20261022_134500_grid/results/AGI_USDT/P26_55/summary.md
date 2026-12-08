# EMA Hourly Continuation — AGI/USDT P26_55

**Symbol:** AGI/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.4225 |
| net_win_rate | 0.4179 |
| gross_profit_factor | 0.7877 |
| gross_win_rate | 0.4275 |
| sharpe_ratio | -6.9811 |
| sortino_ratio | -2.7210 |
| max_drawdown | 0.8350 |
| cagr | -0.7298 |
| net_avg_win | 35.2532 |
| net_avg_loss | -59.8897 |
| avg_hold_time_bars | 6.7995 |
| exposure | 0.2346 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
