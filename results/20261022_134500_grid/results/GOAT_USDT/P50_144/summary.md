# EMA Hourly Continuation — GOAT/USDT P50_144

**Symbol:** GOAT/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.5642 |
| net_win_rate | 0.4493 |
| gross_profit_factor | 0.8446 |
| gross_win_rate | 0.4565 |
| sharpe_ratio | -4.1106 |
| sortino_ratio | -1.2974 |
| max_drawdown | 0.5833 |
| cagr | -0.4621 |
| net_avg_win | 60.0778 |
| net_avg_loss | -86.8628 |
| avg_hold_time_bars | 13.4638 |
| exposure | 0.3071 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
