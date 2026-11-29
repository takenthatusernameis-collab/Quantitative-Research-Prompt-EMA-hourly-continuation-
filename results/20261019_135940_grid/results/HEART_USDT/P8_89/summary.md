# EMA Hourly Continuation — HEART/USDT P8_89

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 585 |
| net_profit_factor | 0.5639 |
| net_win_rate | 0.4479 |
| gross_profit_factor | 0.7914 |
| gross_win_rate | 0.4547 |
| sharpe_ratio | -4.0136 |
| sortino_ratio | -1.3545 |
| max_drawdown | 0.8137 |
| cagr | -0.4819 |
| net_avg_win | 39.8938 |
| net_avg_loss | -57.3834 |
| avg_hold_time_bars | 24.3350 |
| exposure | 0.6471 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
