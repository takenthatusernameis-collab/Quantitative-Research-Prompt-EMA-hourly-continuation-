# EMA Hourly Continuation — ACT/USDT P55_100

**Symbol:** ACT/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.5656 |
| net_win_rate | 0.4468 |
| gross_profit_factor | 0.8394 |
| gross_win_rate | 0.4468 |
| sharpe_ratio | -4.2314 |
| sortino_ratio | -1.3539 |
| max_drawdown | 0.5895 |
| cagr | -0.4742 |
| net_avg_win | 60.5006 |
| net_avg_loss | -86.3955 |
| avg_hold_time_bars | 9.4433 |
| exposure | 0.2219 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
