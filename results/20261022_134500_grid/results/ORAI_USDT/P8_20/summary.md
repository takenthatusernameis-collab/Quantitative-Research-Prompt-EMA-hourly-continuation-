# EMA Hourly Continuation — ORAI/USDT P8_20

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 883 |
| net_profit_factor | 0.4522 |
| net_win_rate | 0.4009 |
| gross_profit_factor | 0.8625 |
| gross_win_rate | 0.4156 |
| sharpe_ratio | -11.3223 |
| sortino_ratio | -6.3569 |
| max_drawdown | 0.9881 |
| cagr | -0.9607 |
| net_avg_win | 23.0373 |
| net_avg_loss | -34.0953 |
| avg_hold_time_bars | 3.1008 |
| exposure | 0.2282 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
