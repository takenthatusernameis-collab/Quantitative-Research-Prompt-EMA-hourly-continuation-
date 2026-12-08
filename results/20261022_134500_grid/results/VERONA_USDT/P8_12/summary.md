# EMA Hourly Continuation — VERONA/USDT P8_12

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 744 |
| net_profit_factor | 0.2690 |
| net_win_rate | 0.3481 |
| gross_profit_factor | 0.8259 |
| gross_win_rate | 0.4288 |
| sharpe_ratio | -15.5582 |
| sortino_ratio | -8.2693 |
| max_drawdown | 0.9980 |
| cagr | -0.9890 |
| net_avg_win | 14.1801 |
| net_avg_loss | -28.1484 |
| avg_hold_time_bars | 2.9919 |
| exposure | 0.1855 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
