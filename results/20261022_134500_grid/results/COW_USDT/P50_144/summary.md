# EMA Hourly Continuation — COW/USDT P50_144

**Symbol:** COW/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 247 |
| net_profit_factor | 0.5771 |
| net_win_rate | 0.4534 |
| gross_profit_factor | 0.8395 |
| gross_win_rate | 0.4534 |
| sharpe_ratio | -3.6474 |
| sortino_ratio | -1.0821 |
| max_drawdown | 0.5125 |
| cagr | -0.4057 |
| net_avg_win | 62.4389 |
| net_avg_loss | -89.7658 |
| avg_hold_time_bars | 13.4291 |
| exposure | 0.2742 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
