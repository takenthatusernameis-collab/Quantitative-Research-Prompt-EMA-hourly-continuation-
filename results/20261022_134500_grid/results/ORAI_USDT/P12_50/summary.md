# EMA Hourly Continuation — ORAI/USDT P12_50

**Symbol:** ORAI/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 647 |
| net_profit_factor | 0.5843 |
| net_win_rate | 0.4420 |
| gross_profit_factor | 0.8532 |
| gross_win_rate | 0.4451 |
| sharpe_ratio | -6.4070 |
| sortino_ratio | -3.0910 |
| max_drawdown | 0.8723 |
| cagr | -0.7755 |
| net_avg_win | 42.7991 |
| net_avg_loss | -58.0281 |
| avg_hold_time_bars | 6.2287 |
| exposure | 0.3358 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
