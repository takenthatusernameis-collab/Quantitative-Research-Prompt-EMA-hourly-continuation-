# EMA Hourly Continuation — WOD/USDT P26_144

**Symbol:** WOD/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.4853 |
| net_win_rate | 0.4363 |
| gross_profit_factor | 0.7760 |
| gross_win_rate | 0.4427 |
| sharpe_ratio | -4.7583 |
| sortino_ratio | -1.5898 |
| max_drawdown | 0.6604 |
| cagr | -0.5425 |
| net_avg_win | 45.2457 |
| net_avg_loss | -72.1610 |
| avg_hold_time_bars | 16.1274 |
| exposure | 0.4220 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
