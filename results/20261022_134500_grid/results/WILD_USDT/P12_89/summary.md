# EMA Hourly Continuation — WILD/USDT P12_89

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.5458 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7518 |
| gross_win_rate | 0.4086 |
| sharpe_ratio | -5.2744 |
| sortino_ratio | -1.8801 |
| max_drawdown | 0.7090 |
| cagr | -0.5844 |
| net_avg_win | 60.0464 |
| net_avg_loss | -73.3439 |
| avg_hold_time_bars | 20.6314 |
| exposure | 0.6018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
