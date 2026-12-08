# EMA Hourly Continuation — VERONA/USDT P12_50

**Symbol:** VERONA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 466 |
| net_profit_factor | 0.3786 |
| net_win_rate | 0.3820 |
| gross_profit_factor | 0.6522 |
| gross_win_rate | 0.4034 |
| sharpe_ratio | -8.5904 |
| sortino_ratio | -3.5241 |
| max_drawdown | 0.9114 |
| cagr | -0.8281 |
| net_avg_win | 31.1648 |
| net_avg_loss | -50.8723 |
| avg_hold_time_bars | 7.5343 |
| exposure | 0.2926 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
