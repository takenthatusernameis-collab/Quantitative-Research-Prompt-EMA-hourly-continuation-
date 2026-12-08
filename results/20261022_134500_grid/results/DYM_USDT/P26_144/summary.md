# EMA Hourly Continuation — DYM/USDT P26_144

**Symbol:** DYM/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 278 |
| net_profit_factor | 0.6998 |
| net_win_rate | 0.4856 |
| gross_profit_factor | 0.9699 |
| gross_win_rate | 0.4928 |
| sharpe_ratio | -2.5109 |
| sortino_ratio | -0.8027 |
| max_drawdown | 0.4114 |
| cagr | -0.3160 |
| net_avg_win | 70.0328 |
| net_avg_loss | -94.4786 |
| avg_hold_time_bars | 20.2374 |
| exposure | 0.4688 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
