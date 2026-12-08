# EMA Hourly Continuation — PNUT/USDT P21_50

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 556 |
| net_profit_factor | 0.5051 |
| net_win_rate | 0.4335 |
| gross_profit_factor | 0.9795 |
| gross_win_rate | 0.4604 |
| sharpe_ratio | -7.8118 |
| sortino_ratio | -3.5187 |
| max_drawdown | 0.9058 |
| cagr | -0.8180 |
| net_avg_win | 38.3271 |
| net_avg_loss | -58.0512 |
| avg_hold_time_bars | 5.0018 |
| exposure | 0.2299 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
