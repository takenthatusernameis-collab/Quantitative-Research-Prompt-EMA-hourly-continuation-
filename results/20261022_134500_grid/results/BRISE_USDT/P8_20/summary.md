# EMA Hourly Continuation — BRISE/USDT P8_20

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 990 |
| net_profit_factor | 0.2300 |
| net_win_rate | 0.2646 |
| gross_profit_factor | 0.4677 |
| gross_win_rate | 0.2677 |
| sharpe_ratio | -19.0853 |
| sortino_ratio | -11.7552 |
| max_drawdown | 0.9995 |
| cagr | -0.9962 |
| net_avg_win | 11.3978 |
| net_avg_loss | -17.8316 |
| avg_hold_time_bars | 2.2101 |
| exposure | 0.1823 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
