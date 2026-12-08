# EMA Hourly Continuation — PEAQ/USDT P26_89

**Symbol:** PEAQ/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.6331 |
| net_win_rate | 0.5028 |
| gross_profit_factor | 0.9487 |
| gross_win_rate | 0.5028 |
| sharpe_ratio | -3.0241 |
| sortino_ratio | -1.0716 |
| max_drawdown | 0.5701 |
| cagr | -0.4071 |
| net_avg_win | 49.8581 |
| net_avg_loss | -79.6470 |
| avg_hold_time_bars | 9.9830 |
| exposure | 0.2928 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
