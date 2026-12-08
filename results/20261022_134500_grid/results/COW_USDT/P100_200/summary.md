# EMA Hourly Continuation — COW/USDT P100_200

**Symbol:** COW/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 192 |
| net_profit_factor | 0.8119 |
| net_win_rate | 0.5417 |
| gross_profit_factor | 1.2170 |
| gross_win_rate | 0.5469 |
| sharpe_ratio | -1.1270 |
| sortino_ratio | -0.3025 |
| max_drawdown | 0.2096 |
| cagr | -0.1314 |
| net_avg_win | 73.3510 |
| net_avg_loss | -106.7762 |
| avg_hold_time_bars | 11.6771 |
| exposure | 0.1853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
