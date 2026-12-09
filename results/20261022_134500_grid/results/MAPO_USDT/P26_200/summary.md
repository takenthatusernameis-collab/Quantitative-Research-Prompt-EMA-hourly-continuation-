# EMA Hourly Continuation — MAPO/USDT P26_200

**Symbol:** MAPO/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 212 |
| net_profit_factor | 0.4522 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7492 |
| gross_win_rate | 0.4292 |
| sharpe_ratio | -4.5872 |
| sortino_ratio | -1.2673 |
| max_drawdown | 0.6003 |
| cagr | -0.4590 |
| net_avg_win | 52.7613 |
| net_avg_loss | -84.4316 |
| avg_hold_time_bars | 28.5849 |
| exposure | 0.5050 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
