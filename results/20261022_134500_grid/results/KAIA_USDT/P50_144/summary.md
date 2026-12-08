# EMA Hourly Continuation — KAIA/USDT P50_144

**Symbol:** KAIA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 274 |
| net_profit_factor | 0.4605 |
| net_win_rate | 0.4562 |
| gross_profit_factor | 0.9493 |
| gross_win_rate | 0.4781 |
| sharpe_ratio | -5.2482 |
| sortino_ratio | -1.6576 |
| max_drawdown | 0.6773 |
| cagr | -0.5531 |
| net_avg_win | 45.8262 |
| net_avg_loss | -83.4891 |
| avg_hold_time_bars | 13.2044 |
| exposure | 0.2990 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
