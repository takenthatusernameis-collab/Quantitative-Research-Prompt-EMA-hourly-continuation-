# EMA Hourly Continuation — NATIX/USDT P26_34

**Symbol:** NATIX/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 527 |
| net_profit_factor | 0.1482 |
| net_win_rate | 0.2751 |
| gross_profit_factor | 0.5962 |
| gross_win_rate | 0.3112 |
| sharpe_ratio | -15.2367 |
| sortino_ratio | -6.9441 |
| max_drawdown | 0.9948 |
| cagr | -0.9782 |
| net_avg_win | 11.9334 |
| net_avg_loss | -30.5690 |
| avg_hold_time_bars | 2.8216 |
| exposure | 0.1239 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
