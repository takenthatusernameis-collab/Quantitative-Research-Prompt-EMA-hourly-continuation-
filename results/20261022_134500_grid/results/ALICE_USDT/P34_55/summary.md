# EMA Hourly Continuation — ALICE/USDT P34_55

**Symbol:** ALICE/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 501 |
| net_profit_factor | 0.4740 |
| net_win_rate | 0.4491 |
| gross_profit_factor | 0.9621 |
| gross_win_rate | 0.4750 |
| sharpe_ratio | -7.5562 |
| sortino_ratio | -3.2619 |
| max_drawdown | 0.8836 |
| cagr | -0.7913 |
| net_avg_win | 35.3721 |
| net_avg_loss | -60.8308 |
| avg_hold_time_bars | 3.5389 |
| exposure | 0.1477 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
