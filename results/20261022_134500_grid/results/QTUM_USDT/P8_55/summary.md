# EMA Hourly Continuation — QTUM/USDT P8_55

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 422 |
| net_profit_factor | 0.5175 |
| net_win_rate | 0.4479 |
| gross_profit_factor | 0.8573 |
| gross_win_rate | 0.4573 |
| sharpe_ratio | -5.8851 |
| sortino_ratio | -2.2834 |
| max_drawdown | 0.7865 |
| cagr | -0.6748 |
| net_avg_win | 44.5728 |
| net_avg_loss | -69.8627 |
| avg_hold_time_bars | 15.2464 |
| exposure | 0.5362 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
