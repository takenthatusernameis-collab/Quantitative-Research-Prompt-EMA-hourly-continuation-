# EMA Hourly Continuation — DRIFT/USDT P21_26

**Symbol:** DRIFT/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 594 |
| net_profit_factor | 0.3307 |
| net_win_rate | 0.3838 |
| gross_profit_factor | 0.8263 |
| gross_win_rate | 0.4360 |
| sharpe_ratio | -11.6427 |
| sortino_ratio | -5.5495 |
| max_drawdown | 0.9793 |
| cagr | -0.9389 |
| net_avg_win | 21.1998 |
| net_avg_loss | -39.9353 |
| avg_hold_time_bars | 2.2744 |
| exposure | 0.1126 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
