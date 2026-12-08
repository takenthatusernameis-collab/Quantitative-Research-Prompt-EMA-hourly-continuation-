# EMA Hourly Continuation — PONKE/USDT P50_144

**Symbol:** PONKE/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 355 |
| net_profit_factor | 0.5502 |
| net_win_rate | 0.4366 |
| gross_profit_factor | 0.8566 |
| gross_win_rate | 0.4394 |
| sharpe_ratio | -5.2128 |
| sortino_ratio | -1.8431 |
| max_drawdown | 0.7200 |
| cagr | -0.5945 |
| net_avg_win | 56.2349 |
| net_avg_loss | -79.2051 |
| avg_hold_time_bars | 10.0225 |
| exposure | 0.2941 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
