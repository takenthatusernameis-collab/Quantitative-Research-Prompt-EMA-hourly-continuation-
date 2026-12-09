# EMA Hourly Continuation — BRISE/USDT P34_55

**Symbol:** BRISE/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 527 |
| net_profit_factor | 0.2360 |
| net_win_rate | 0.2732 |
| gross_profit_factor | 0.4420 |
| gross_win_rate | 0.2732 |
| sharpe_ratio | -13.3690 |
| sortino_ratio | -6.0387 |
| max_drawdown | 0.9805 |
| cagr | -0.9433 |
| net_avg_win | 21.0284 |
| net_avg_loss | -33.5030 |
| avg_hold_time_bars | 2.8292 |
| exposure | 0.1242 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
