# EMA Hourly Continuation — NATIX/USDT P20_200

**Symbol:** NATIX/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 99 |
| net_profit_factor | 0.8318 |
| net_win_rate | 0.5051 |
| gross_profit_factor | 1.0266 |
| gross_win_rate | 0.5051 |
| sharpe_ratio | -0.7064 |
| sortino_ratio | -0.1362 |
| max_drawdown | 0.1507 |
| cagr | -0.0614 |
| net_avg_win | 82.1968 |
| net_avg_loss | -100.8302 |
| avg_hold_time_bars | 89.3131 |
| exposure | 0.7368 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
