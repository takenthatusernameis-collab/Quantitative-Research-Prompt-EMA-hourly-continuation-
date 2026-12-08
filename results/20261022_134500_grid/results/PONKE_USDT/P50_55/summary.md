# EMA Hourly Continuation — PONKE/USDT P50_55

**Symbol:** PONKE/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 577 |
| net_profit_factor | 0.2293 |
| net_win_rate | 0.3137 |
| gross_profit_factor | 0.7398 |
| gross_win_rate | 0.3692 |
| sharpe_ratio | -14.6107 |
| sortino_ratio | -6.9107 |
| max_drawdown | 0.9938 |
| cagr | -0.9749 |
| net_avg_win | 16.3319 |
| net_avg_loss | -32.5613 |
| avg_hold_time_bars | 2.0104 |
| exposure | 0.0959 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
