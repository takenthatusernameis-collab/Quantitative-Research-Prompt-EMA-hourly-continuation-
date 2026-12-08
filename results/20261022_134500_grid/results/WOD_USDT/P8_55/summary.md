# EMA Hourly Continuation — WOD/USDT P8_55

**Symbol:** WOD/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 533 |
| net_profit_factor | 0.3989 |
| net_win_rate | 0.4034 |
| gross_profit_factor | 0.8338 |
| gross_win_rate | 0.4353 |
| sharpe_ratio | -7.9848 |
| sortino_ratio | -3.4589 |
| max_drawdown | 0.9123 |
| cagr | -0.8277 |
| net_avg_win | 28.0849 |
| net_avg_loss | -47.6067 |
| avg_hold_time_bars | 11.0225 |
| exposure | 0.4896 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
