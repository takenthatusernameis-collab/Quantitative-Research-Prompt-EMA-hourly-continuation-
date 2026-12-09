# EMA Hourly Continuation — SPA/USDT P12_89

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 431 |
| net_profit_factor | 0.4358 |
| net_win_rate | 0.4200 |
| gross_profit_factor | 0.7415 |
| gross_win_rate | 0.4223 |
| sharpe_ratio | -6.8730 |
| sortino_ratio | -2.7074 |
| max_drawdown | 0.8397 |
| cagr | -0.7343 |
| net_avg_win | 35.7365 |
| net_avg_loss | -59.3634 |
| avg_hold_time_bars | 12.9095 |
| exposure | 0.4637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
