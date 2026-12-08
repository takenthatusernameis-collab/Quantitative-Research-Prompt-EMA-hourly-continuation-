# EMA Hourly Continuation — GOAT/USDT P12_50

**Symbol:** GOAT/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 614 |
| net_profit_factor | 0.4348 |
| net_win_rate | 0.4218 |
| gross_profit_factor | 0.7175 |
| gross_win_rate | 0.4332 |
| sharpe_ratio | -8.2580 |
| sortino_ratio | -3.8708 |
| max_drawdown | 0.9348 |
| cagr | -0.8521 |
| net_avg_win | 27.5860 |
| net_avg_loss | -46.2845 |
| avg_hold_time_bars | 7.7459 |
| exposure | 0.3931 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
