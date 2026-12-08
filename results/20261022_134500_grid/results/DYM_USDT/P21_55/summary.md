# EMA Hourly Continuation — DYM/USDT P21_55

**Symbol:** DYM/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.6308 |
| net_win_rate | 0.5165 |
| gross_profit_factor | 1.0744 |
| gross_win_rate | 0.5231 |
| sharpe_ratio | -3.8536 |
| sortino_ratio | -1.5785 |
| max_drawdown | 0.6509 |
| cagr | -0.5236 |
| net_avg_win | 46.3726 |
| net_avg_loss | -78.5282 |
| avg_hold_time_bars | 7.0593 |
| exposure | 0.2677 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
