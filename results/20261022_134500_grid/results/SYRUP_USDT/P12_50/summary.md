# EMA Hourly Continuation — SYRUP/USDT P12_50

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.5794 |
| net_win_rate | 0.4674 |
| gross_profit_factor | 0.8936 |
| gross_win_rate | 0.4767 |
| sharpe_ratio | -5.1585 |
| sortino_ratio | -2.2716 |
| max_drawdown | 0.7856 |
| cagr | -0.6625 |
| net_avg_win | 42.6348 |
| net_avg_loss | -64.5810 |
| avg_hold_time_bars | 9.1266 |
| exposure | 0.4051 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
