# EMA Hourly Continuation — DMTR/USDT P12_34

**Symbol:** DMTR/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 552 |
| net_profit_factor | 0.4239 |
| net_win_rate | 0.4185 |
| gross_profit_factor | 0.7695 |
| gross_win_rate | 0.4366 |
| sharpe_ratio | -8.3604 |
| sortino_ratio | -3.7472 |
| max_drawdown | 0.9225 |
| cagr | -0.8421 |
| net_avg_win | 29.3096 |
| net_avg_loss | -49.7582 |
| avg_hold_time_bars | 5.2826 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
