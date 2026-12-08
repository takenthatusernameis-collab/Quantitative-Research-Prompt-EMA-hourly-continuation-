# EMA Hourly Continuation — AGI/USDT P100_200

**Symbol:** AGI/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 194 |
| net_profit_factor | 0.5836 |
| net_win_rate | 0.4691 |
| gross_profit_factor | 0.8625 |
| gross_win_rate | 0.4742 |
| sharpe_ratio | -2.8063 |
| sortino_ratio | -0.7515 |
| max_drawdown | 0.4157 |
| cagr | -0.2964 |
| net_avg_win | 58.8633 |
| net_avg_loss | -89.1058 |
| avg_hold_time_bars | 14.5309 |
| exposure | 0.2349 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
