# EMA Hourly Continuation — PNUT/USDT P50_144

**Symbol:** PNUT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 292 |
| net_profit_factor | 0.6111 |
| net_win_rate | 0.4589 |
| gross_profit_factor | 0.9372 |
| gross_win_rate | 0.4692 |
| sharpe_ratio | -3.9781 |
| sortino_ratio | -1.2902 |
| max_drawdown | 0.5959 |
| cagr | -0.4607 |
| net_avg_win | 67.2858 |
| net_avg_loss | -93.3799 |
| avg_hold_time_bars | 13.8973 |
| exposure | 0.3354 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
