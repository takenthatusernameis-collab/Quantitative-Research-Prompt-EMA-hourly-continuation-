# EMA Hourly Continuation — ALICE/USDT P34_100

**Symbol:** ALICE/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 389 |
| net_profit_factor | 0.5090 |
| net_win_rate | 0.4473 |
| gross_profit_factor | 0.8590 |
| gross_win_rate | 0.4653 |
| sharpe_ratio | -5.4393 |
| sortino_ratio | -2.0492 |
| max_drawdown | 0.7425 |
| cagr | -0.6235 |
| net_avg_win | 43.9487 |
| net_avg_loss | -69.8757 |
| avg_hold_time_bars | 8.0283 |
| exposure | 0.2602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
