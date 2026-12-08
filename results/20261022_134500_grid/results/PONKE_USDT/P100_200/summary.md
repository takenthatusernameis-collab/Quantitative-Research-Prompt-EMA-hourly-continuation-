# EMA Hourly Continuation — PONKE/USDT P100_200

**Symbol:** PONKE/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.5617 |
| net_win_rate | 0.4232 |
| gross_profit_factor | 0.8188 |
| gross_win_rate | 0.4266 |
| sharpe_ratio | -4.7018 |
| sortino_ratio | -1.5248 |
| max_drawdown | 0.6389 |
| cagr | -0.5161 |
| net_avg_win | 65.4107 |
| net_avg_loss | -85.4464 |
| avg_hold_time_bars | 8.3208 |
| exposure | 0.2015 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
