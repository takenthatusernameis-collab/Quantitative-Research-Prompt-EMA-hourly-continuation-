# EMA Hourly Continuation — ALICE/USDT P100_144

**Symbol:** ALICE/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 301 |
| net_profit_factor | 0.4289 |
| net_win_rate | 0.4518 |
| gross_profit_factor | 0.8774 |
| gross_win_rate | 0.4751 |
| sharpe_ratio | -5.5542 |
| sortino_ratio | -1.8466 |
| max_drawdown | 0.7087 |
| cagr | -0.5908 |
| net_avg_win | 38.9911 |
| net_avg_loss | -74.9229 |
| avg_hold_time_bars | 4.4120 |
| exposure | 0.1107 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
