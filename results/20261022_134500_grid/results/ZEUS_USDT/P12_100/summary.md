# EMA Hourly Continuation — ZEUS/USDT P12_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.5251 |
| net_win_rate | 0.3770 |
| gross_profit_factor | 0.7164 |
| gross_win_rate | 0.3820 |
| sharpe_ratio | -8.3515 |
| sortino_ratio | -3.9000 |
| max_drawdown | 0.9258 |
| cagr | -0.8462 |
| net_avg_win | 44.3639 |
| net_avg_loss | -51.1413 |
| avg_hold_time_bars | 10.7049 |
| exposure | 0.5442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
