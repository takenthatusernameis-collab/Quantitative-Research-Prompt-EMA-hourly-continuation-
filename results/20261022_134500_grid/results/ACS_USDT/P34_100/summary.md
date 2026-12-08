# EMA Hourly Continuation — ACS/USDT P34_100

**Symbol:** ACS/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 482 |
| net_profit_factor | 0.2526 |
| net_win_rate | 0.3278 |
| gross_profit_factor | 0.4548 |
| gross_win_rate | 0.3485 |
| sharpe_ratio | -10.8215 |
| sortino_ratio | -4.5246 |
| max_drawdown | 0.9558 |
| cagr | -0.8951 |
| net_avg_win | 20.4363 |
| net_avg_loss | -39.4589 |
| avg_hold_time_bars | 8.7469 |
| exposure | 0.3485 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
