# EMA Hourly Continuation — NAKA/USDT P26_200

**Symbol:** NAKA/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 168 |
| net_profit_factor | 0.7089 |
| net_win_rate | 0.4881 |
| gross_profit_factor | 0.9831 |
| gross_win_rate | 0.4940 |
| sharpe_ratio | -1.9549 |
| sortino_ratio | -0.4859 |
| max_drawdown | 0.3279 |
| cagr | -0.2009 |
| net_avg_win | 78.5416 |
| net_avg_loss | -105.6397 |
| avg_hold_time_bars | 44.5179 |
| exposure | 0.6232 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
