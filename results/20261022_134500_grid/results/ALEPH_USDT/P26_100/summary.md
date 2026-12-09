# EMA Hourly Continuation — ALEPH/USDT P26_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 334 |
| net_profit_factor | 0.5523 |
| net_win_rate | 0.4760 |
| gross_profit_factor | 0.8843 |
| gross_win_rate | 0.4820 |
| sharpe_ratio | -4.1978 |
| sortino_ratio | -1.4491 |
| max_drawdown | 0.6440 |
| cagr | -0.5066 |
| net_avg_win | 48.1120 |
| net_avg_loss | -79.1459 |
| avg_hold_time_bars | 10.0659 |
| exposure | 0.2802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
