# EMA Hourly Continuation — BRISE/USDT P12_100

**Symbol:** BRISE/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 543 |
| net_profit_factor | 0.4287 |
| net_win_rate | 0.3591 |
| gross_profit_factor | 0.6253 |
| gross_win_rate | 0.3591 |
| sharpe_ratio | -9.0765 |
| sortino_ratio | -4.0658 |
| max_drawdown | 0.9300 |
| cagr | -0.8528 |
| net_avg_win | 35.6875 |
| net_avg_loss | -46.6509 |
| avg_hold_time_bars | 11.9429 |
| exposure | 0.5404 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
