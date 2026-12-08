# EMA Hourly Continuation — PONKE/USDT P100_144

**Symbol:** PONKE/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 352 |
| net_profit_factor | 0.5051 |
| net_win_rate | 0.4091 |
| gross_profit_factor | 0.8550 |
| gross_win_rate | 0.4205 |
| sharpe_ratio | -6.4298 |
| sortino_ratio | -2.2972 |
| max_drawdown | 0.7864 |
| cagr | -0.6707 |
| net_avg_win | 55.5897 |
| net_avg_loss | -76.1940 |
| avg_hold_time_bars | 5.0881 |
| exposure | 0.1480 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
