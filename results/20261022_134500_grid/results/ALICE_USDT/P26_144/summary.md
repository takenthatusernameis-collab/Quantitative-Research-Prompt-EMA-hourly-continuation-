# EMA Hourly Continuation — ALICE/USDT P26_144

**Symbol:** ALICE/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 339 |
| net_profit_factor | 0.5496 |
| net_win_rate | 0.4454 |
| gross_profit_factor | 0.8262 |
| gross_win_rate | 0.4602 |
| sharpe_ratio | -4.4013 |
| sortino_ratio | -1.5466 |
| max_drawdown | 0.6422 |
| cagr | -0.5164 |
| net_avg_win | 50.9336 |
| net_avg_loss | -74.4395 |
| avg_hold_time_bars | 14.2743 |
| exposure | 0.4032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
