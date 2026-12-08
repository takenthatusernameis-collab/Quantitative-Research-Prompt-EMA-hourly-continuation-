# EMA Hourly Continuation — DYM/USDT P21_50

**Symbol:** DYM/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.5935 |
| net_win_rate | 0.5064 |
| gross_profit_factor | 1.0546 |
| gross_win_rate | 0.5212 |
| sharpe_ratio | -4.3251 |
| sortino_ratio | -1.8134 |
| max_drawdown | 0.6958 |
| cagr | -0.5700 |
| net_avg_win | 41.8624 |
| net_avg_loss | -72.3499 |
| avg_hold_time_bars | 6.1780 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
