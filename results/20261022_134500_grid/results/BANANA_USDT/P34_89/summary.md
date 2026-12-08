# EMA Hourly Continuation — BANANA/USDT P34_89

**Symbol:** BANANA/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.6138 |
| net_win_rate | 0.4757 |
| gross_profit_factor | 1.0643 |
| gross_win_rate | 0.5038 |
| sharpe_ratio | -4.6431 |
| sortino_ratio | -1.7533 |
| max_drawdown | 0.7098 |
| cagr | -0.5656 |
| net_avg_win | 58.4261 |
| net_avg_loss | -86.3638 |
| avg_hold_time_bars | 8.5371 |
| exposure | 0.2759 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
