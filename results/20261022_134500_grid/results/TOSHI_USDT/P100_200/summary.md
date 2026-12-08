# EMA Hourly Continuation — TOSHI/USDT P100_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 228 |
| net_profit_factor | 0.5749 |
| net_win_rate | 0.4825 |
| gross_profit_factor | 0.9559 |
| gross_win_rate | 0.4956 |
| sharpe_ratio | -3.4061 |
| sortino_ratio | -0.9860 |
| max_drawdown | 0.4840 |
| cagr | -0.3706 |
| net_avg_win | 58.0778 |
| net_avg_loss | -94.1778 |
| avg_hold_time_bars | 9.0482 |
| exposure | 0.1705 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
