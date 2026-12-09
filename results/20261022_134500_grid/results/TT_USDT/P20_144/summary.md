# EMA Hourly Continuation — TT/USDT P20_144

**Symbol:** TT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 745 |
| net_profit_factor | 0.4382 |
| net_win_rate | 0.3409 |
| gross_profit_factor | 0.6652 |
| gross_win_rate | 0.3450 |
| sharpe_ratio | -8.5231 |
| sortino_ratio | -3.2551 |
| max_drawdown | 0.9822 |
| cagr | -0.7938 |
| net_avg_win | 30.1349 |
| net_avg_loss | -35.5763 |
| avg_hold_time_bars | 16.3248 |
| exposure | 0.5503 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
