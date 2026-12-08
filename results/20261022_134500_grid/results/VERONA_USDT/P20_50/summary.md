# EMA Hourly Continuation — VERONA/USDT P20_50

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.3715 |
| net_win_rate | 0.3771 |
| gross_profit_factor | 0.6883 |
| gross_win_rate | 0.4057 |
| sharpe_ratio | -8.4814 |
| sortino_ratio | -3.3396 |
| max_drawdown | 0.8986 |
| cagr | -0.8060 |
| net_avg_win | 33.4585 |
| net_avg_loss | -54.5151 |
| avg_hold_time_bars | 6.0263 |
| exposure | 0.2104 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
