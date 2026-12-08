# EMA Hourly Continuation — GAS/USDT P55_100

**Symbol:** GAS/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.4082 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.8359 |
| gross_win_rate | 0.4461 |
| sharpe_ratio | -7.1654 |
| sortino_ratio | -2.5759 |
| max_drawdown | 0.8245 |
| cagr | -0.7142 |
| net_avg_win | 39.2811 |
| net_avg_loss | -69.6356 |
| avg_hold_time_bars | 7.2012 |
| exposure | 0.2058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
