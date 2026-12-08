# EMA Hourly Continuation — ALICE/USDT P55_144

**Symbol:** ALICE/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.5834 |
| net_win_rate | 0.4650 |
| gross_profit_factor | 0.9174 |
| gross_win_rate | 0.4777 |
| sharpe_ratio | -4.0261 |
| sortino_ratio | -1.3620 |
| max_drawdown | 0.5968 |
| cagr | -0.4742 |
| net_avg_win | 56.1653 |
| net_avg_loss | -83.6597 |
| avg_hold_time_bars | 10.0701 |
| exposure | 0.2635 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
