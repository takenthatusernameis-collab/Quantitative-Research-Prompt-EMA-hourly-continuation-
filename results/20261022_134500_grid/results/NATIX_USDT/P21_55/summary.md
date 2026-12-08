# EMA Hourly Continuation — NATIX/USDT P21_55

**Symbol:** NATIX/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 478 |
| net_profit_factor | 0.3284 |
| net_win_rate | 0.3556 |
| gross_profit_factor | 0.7189 |
| gross_win_rate | 0.3682 |
| sharpe_ratio | -9.8590 |
| sortino_ratio | -4.1046 |
| max_drawdown | 0.9429 |
| cagr | -0.8734 |
| net_avg_win | 27.0642 |
| net_avg_loss | -45.4915 |
| avg_hold_time_bars | 6.1883 |
| exposure | 0.2465 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
