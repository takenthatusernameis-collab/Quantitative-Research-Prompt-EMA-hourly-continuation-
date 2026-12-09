# EMA Hourly Continuation — COQ/USDT P26_89

**Symbol:** COQ/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 468 |
| net_profit_factor | 0.4702 |
| net_win_rate | 0.3590 |
| gross_profit_factor | 0.6664 |
| gross_win_rate | 0.3590 |
| sharpe_ratio | -8.3666 |
| sortino_ratio | -3.4480 |
| max_drawdown | 0.8994 |
| cagr | -0.8108 |
| net_avg_win | 47.4334 |
| net_avg_loss | -56.4896 |
| avg_hold_time_bars | 7.9017 |
| exposure | 0.3082 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
