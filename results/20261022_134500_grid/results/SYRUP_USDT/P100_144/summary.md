# EMA Hourly Continuation — SYRUP/USDT P100_144

**Symbol:** SYRUP/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 250 |
| net_profit_factor | 0.4862 |
| net_win_rate | 0.4560 |
| gross_profit_factor | 0.8762 |
| gross_win_rate | 0.4720 |
| sharpe_ratio | -4.5206 |
| sortino_ratio | -1.3609 |
| max_drawdown | 0.5975 |
| cagr | -0.4810 |
| net_avg_win | 49.4481 |
| net_avg_loss | -85.2521 |
| avg_hold_time_bars | 4.0760 |
| exposure | 0.0842 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
