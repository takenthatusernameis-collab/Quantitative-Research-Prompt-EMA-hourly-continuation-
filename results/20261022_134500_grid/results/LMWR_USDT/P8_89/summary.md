# EMA Hourly Continuation — LMWR/USDT P8_89

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.5245 |
| net_win_rate | 0.4490 |
| gross_profit_factor | 0.8515 |
| gross_win_rate | 0.4569 |
| sharpe_ratio | -6.1540 |
| sortino_ratio | -2.6394 |
| max_drawdown | 0.8339 |
| cagr | -0.7182 |
| net_avg_win | 39.6750 |
| net_avg_loss | -61.6417 |
| avg_hold_time_bars | 13.7843 |
| exposure | 0.5858 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
