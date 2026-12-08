# EMA Hourly Continuation — PNUT/USDT P26_50

**Symbol:** PNUT/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 543 |
| net_profit_factor | 0.4666 |
| net_win_rate | 0.4346 |
| gross_profit_factor | 0.9173 |
| gross_win_rate | 0.4586 |
| sharpe_ratio | -8.0508 |
| sortino_ratio | -3.5977 |
| max_drawdown | 0.9109 |
| cagr | -0.8252 |
| net_avg_win | 33.7406 |
| net_avg_loss | -55.5823 |
| avg_hold_time_bars | 4.2836 |
| exposure | 0.1922 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
