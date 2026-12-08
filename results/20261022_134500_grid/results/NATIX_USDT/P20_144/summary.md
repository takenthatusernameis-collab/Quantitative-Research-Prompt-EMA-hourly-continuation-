# EMA Hourly Continuation — NATIX/USDT P20_144

**Symbol:** NATIX/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 138 |
| net_profit_factor | 0.7768 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0085 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -1.2066 |
| sortino_ratio | -0.2740 |
| max_drawdown | 0.2026 |
| cagr | -0.1191 |
| net_avg_win | 80.4230 |
| net_avg_loss | -103.5365 |
| avg_hold_time_bars | 56.9710 |
| exposure | 0.6552 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
