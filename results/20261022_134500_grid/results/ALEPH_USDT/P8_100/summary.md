# EMA Hourly Continuation — ALEPH/USDT P8_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 427 |
| net_profit_factor | 0.5067 |
| net_win_rate | 0.4450 |
| gross_profit_factor | 0.7850 |
| gross_win_rate | 0.4614 |
| sharpe_ratio | -5.2346 |
| sortino_ratio | -2.0457 |
| max_drawdown | 0.7493 |
| cagr | -0.6267 |
| net_avg_win | 40.0378 |
| net_avg_loss | -63.3493 |
| avg_hold_time_bars | 14.6464 |
| exposure | 0.5212 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
