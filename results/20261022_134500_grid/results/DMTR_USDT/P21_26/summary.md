# EMA Hourly Continuation — DMTR/USDT P21_26

**Symbol:** DMTR/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.2475 |
| net_win_rate | 0.3593 |
| gross_profit_factor | 0.7333 |
| gross_win_rate | 0.3984 |
| sharpe_ratio | -12.5798 |
| sortino_ratio | -5.5003 |
| max_drawdown | 0.9833 |
| cagr | -0.9481 |
| net_avg_win | 18.4636 |
| net_avg_loss | -41.8509 |
| avg_hold_time_bars | 2.5010 |
| exposure | 0.1015 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
