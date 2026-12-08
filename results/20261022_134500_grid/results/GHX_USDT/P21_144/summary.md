# EMA Hourly Continuation — GHX/USDT P21_144

**Symbol:** GHX/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 357 |
| net_profit_factor | 0.2763 |
| net_win_rate | 0.3417 |
| gross_profit_factor | 0.4674 |
| gross_win_rate | 0.3529 |
| sharpe_ratio | -8.3960 |
| sortino_ratio | -3.0328 |
| max_drawdown | 0.8737 |
| cagr | -0.7784 |
| net_avg_win | 27.3222 |
| net_avg_loss | -51.3363 |
| avg_hold_time_bars | 15.1765 |
| exposure | 0.4515 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
