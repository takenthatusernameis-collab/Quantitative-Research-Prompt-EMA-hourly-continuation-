# EMA Hourly Continuation — VERONA/USDT P26_200

**Symbol:** VERONA/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.5463 |
| net_win_rate | 0.4141 |
| gross_profit_factor | 0.7177 |
| gross_win_rate | 0.4141 |
| sharpe_ratio | -3.8804 |
| sortino_ratio | -1.1133 |
| max_drawdown | 0.5282 |
| cagr | -0.4044 |
| net_avg_win | 65.1103 |
| net_avg_loss | -84.2293 |
| avg_hold_time_bars | 25.2907 |
| exposure | 0.4784 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
