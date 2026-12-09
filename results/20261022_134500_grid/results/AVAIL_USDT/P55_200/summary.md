# EMA Hourly Continuation — AVAIL/USDT P55_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 208 |
| net_profit_factor | 0.4796 |
| net_win_rate | 0.4231 |
| gross_profit_factor | 0.6555 |
| gross_win_rate | 0.4231 |
| sharpe_ratio | -3.7267 |
| sortino_ratio | -1.0270 |
| max_drawdown | 0.5262 |
| cagr | -0.3814 |
| net_avg_win | 50.4858 |
| net_avg_loss | -77.1931 |
| avg_hold_time_bars | 23.0577 |
| exposure | 0.3997 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
