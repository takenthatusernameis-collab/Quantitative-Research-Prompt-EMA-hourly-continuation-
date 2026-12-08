# EMA Hourly Continuation — PORTAL/USDT P26_200

**Symbol:** PORTAL/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.7186 |
| net_win_rate | 0.4874 |
| gross_profit_factor | 0.9436 |
| gross_win_rate | 0.4874 |
| sharpe_ratio | -2.1096 |
| sortino_ratio | -0.6261 |
| max_drawdown | 0.3540 |
| cagr | -0.2544 |
| net_avg_win | 72.8792 |
| net_avg_loss | -96.4322 |
| avg_hold_time_bars | 29.0546 |
| exposure | 0.5763 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
