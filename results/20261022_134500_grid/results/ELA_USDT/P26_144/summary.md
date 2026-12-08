# EMA Hourly Continuation — ELA/USDT P26_144

**Symbol:** ELA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 349 |
| net_profit_factor | 0.4883 |
| net_win_rate | 0.4155 |
| gross_profit_factor | 0.7077 |
| gross_win_rate | 0.4183 |
| sharpe_ratio | -5.1869 |
| sortino_ratio | -1.8481 |
| max_drawdown | 0.6973 |
| cagr | -0.5821 |
| net_avg_win | 45.9010 |
| net_avg_loss | -66.8092 |
| avg_hold_time_bars | 15.6934 |
| exposure | 0.4564 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
