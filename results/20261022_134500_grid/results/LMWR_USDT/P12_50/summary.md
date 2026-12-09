# EMA Hourly Continuation — LMWR/USDT P12_50

**Symbol:** LMWR/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 639 |
| net_profit_factor | 0.4653 |
| net_win_rate | 0.4304 |
| gross_profit_factor | 0.8390 |
| gross_win_rate | 0.4429 |
| sharpe_ratio | -8.4126 |
| sortino_ratio | -4.0469 |
| max_drawdown | 0.9374 |
| cagr | -0.8615 |
| net_avg_win | 29.5295 |
| net_avg_loss | -47.9496 |
| avg_hold_time_bars | 7.1283 |
| exposure | 0.3796 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
