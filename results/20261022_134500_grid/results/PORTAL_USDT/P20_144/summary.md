# EMA Hourly Continuation — PORTAL/USDT P20_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.6320 |
| net_win_rate | 0.4656 |
| gross_profit_factor | 0.8869 |
| gross_win_rate | 0.4682 |
| sharpe_ratio | -3.8534 |
| sortino_ratio | -1.4681 |
| max_drawdown | 0.6247 |
| cagr | -0.4946 |
| net_avg_win | 56.9909 |
| net_avg_loss | -78.5809 |
| avg_hold_time_bars | 14.8702 |
| exposure | 0.4870 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
