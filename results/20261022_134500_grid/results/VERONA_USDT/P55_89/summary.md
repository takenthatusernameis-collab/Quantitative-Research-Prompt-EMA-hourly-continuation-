# EMA Hourly Continuation — VERONA/USDT P55_89

**Symbol:** VERONA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.4257 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.7729 |
| gross_win_rate | 0.4516 |
| sharpe_ratio | -5.3639 |
| sortino_ratio | -1.7171 |
| max_drawdown | 0.6857 |
| cagr | -0.5651 |
| net_avg_win | 40.6730 |
| net_avg_loss | -76.4290 |
| avg_hold_time_bars | 6.2867 |
| exposure | 0.1462 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
