# EMA Hourly Continuation — BANANA/USDT P8_89

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 370 |
| net_profit_factor | 0.5858 |
| net_win_rate | 0.4649 |
| gross_profit_factor | 0.9467 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -4.5634 |
| sortino_ratio | -1.6546 |
| max_drawdown | 0.6901 |
| cagr | -0.5527 |
| net_avg_win | 55.1426 |
| net_avg_loss | -81.7777 |
| avg_hold_time_bars | 21.1297 |
| exposure | 0.6463 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
