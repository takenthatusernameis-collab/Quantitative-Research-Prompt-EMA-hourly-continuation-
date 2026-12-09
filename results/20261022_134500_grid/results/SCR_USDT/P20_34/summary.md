# EMA Hourly Continuation — SCR/USDT P20_34

**Symbol:** SCR/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 602 |
| net_profit_factor | 0.4325 |
| net_win_rate | 0.4601 |
| gross_profit_factor | 0.9409 |
| gross_win_rate | 0.4751 |
| sharpe_ratio | -8.8057 |
| sortino_ratio | -4.1441 |
| max_drawdown | 0.9433 |
| cagr | -0.8736 |
| net_avg_win | 25.8907 |
| net_avg_loss | -51.0249 |
| avg_hold_time_bars | 2.9734 |
| exposure | 0.1492 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
