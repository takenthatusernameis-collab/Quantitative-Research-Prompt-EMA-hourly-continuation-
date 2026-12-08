# EMA Hourly Continuation — PNUT/USDT P12_34

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 707 |
| net_profit_factor | 0.4619 |
| net_win_rate | 0.4356 |
| gross_profit_factor | 0.8714 |
| gross_win_rate | 0.4526 |
| sharpe_ratio | -9.4012 |
| sortino_ratio | -4.7588 |
| max_drawdown | 0.9634 |
| cagr | -0.9050 |
| net_avg_win | 26.7859 |
| net_avg_loss | -44.7692 |
| avg_hold_time_bars | 4.4173 |
| exposure | 0.2581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
