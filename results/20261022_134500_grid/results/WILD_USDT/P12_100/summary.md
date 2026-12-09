# EMA Hourly Continuation — WILD/USDT P12_100

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 221 |
| net_profit_factor | 0.5958 |
| net_win_rate | 0.4344 |
| gross_profit_factor | 0.8298 |
| gross_win_rate | 0.4389 |
| sharpe_ratio | -3.5359 |
| sortino_ratio | -1.0009 |
| max_drawdown | 0.4995 |
| cagr | -0.3744 |
| net_avg_win | 72.7740 |
| net_avg_loss | -93.8100 |
| avg_hold_time_bars | 40.6606 |
| exposure | 0.7488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
