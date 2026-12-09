# EMA Hourly Continuation — STORJ/USDT P8_89

**Symbol:** STORJ/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.4771 |
| net_win_rate | 0.4415 |
| gross_profit_factor | 0.8037 |
| gross_win_rate | 0.4558 |
| sharpe_ratio | -5.5419 |
| sortino_ratio | -2.1591 |
| max_drawdown | 0.7565 |
| cagr | -0.6426 |
| net_avg_win | 37.2651 |
| net_avg_loss | -61.7556 |
| avg_hold_time_bars | 18.3508 |
| exposure | 0.6408 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
