# EMA Hourly Continuation — PNUT/USDT P34_55

**Symbol:** PNUT/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.4355 |
| net_win_rate | 0.4216 |
| gross_profit_factor | 0.8742 |
| gross_win_rate | 0.4431 |
| sharpe_ratio | -8.5481 |
| sortino_ratio | -3.7189 |
| max_drawdown | 0.9188 |
| cagr | -0.8358 |
| net_avg_win | 32.9289 |
| net_avg_loss | -55.1012 |
| avg_hold_time_bars | 3.8588 |
| exposure | 0.1627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
