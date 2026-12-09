# EMA Hourly Continuation — ZEUS/USDT P26_50

**Symbol:** ZEUS/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 717 |
| net_profit_factor | 0.4695 |
| net_win_rate | 0.3459 |
| gross_profit_factor | 0.7808 |
| gross_win_rate | 0.3556 |
| sharpe_ratio | -12.3044 |
| sortino_ratio | -6.3173 |
| max_drawdown | 0.9862 |
| cagr | -0.9550 |
| net_avg_win | 35.1780 |
| net_avg_loss | -39.6188 |
| avg_hold_time_bars | 2.8145 |
| exposure | 0.1682 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
