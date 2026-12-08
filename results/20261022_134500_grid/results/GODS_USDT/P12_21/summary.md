# EMA Hourly Continuation — GODS/USDT P12_21

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 591 |
| net_profit_factor | 0.2086 |
| net_win_rate | 0.3926 |
| gross_profit_factor | 0.6657 |
| gross_win_rate | 0.4704 |
| sharpe_ratio | -12.0039 |
| sortino_ratio | -5.6428 |
| max_drawdown | 0.9837 |
| cagr | -0.9502 |
| net_avg_win | 11.1760 |
| net_avg_loss | -34.6196 |
| avg_hold_time_bars | 3.3046 |
| exposure | 0.1628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
