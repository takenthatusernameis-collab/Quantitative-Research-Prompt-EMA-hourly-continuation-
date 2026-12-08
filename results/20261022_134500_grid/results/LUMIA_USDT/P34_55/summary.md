# EMA Hourly Continuation — LUMIA/USDT P34_55

**Symbol:** LUMIA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.4763 |
| net_win_rate | 0.4569 |
| gross_profit_factor | 0.8467 |
| gross_win_rate | 0.4713 |
| sharpe_ratio | -5.7762 |
| sortino_ratio | -2.2612 |
| max_drawdown | 0.7890 |
| cagr | -0.6606 |
| net_avg_win | 36.9152 |
| net_avg_loss | -65.2097 |
| avg_hold_time_bars | 9.2273 |
| exposure | 0.3188 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
