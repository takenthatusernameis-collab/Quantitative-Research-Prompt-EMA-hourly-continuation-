# EMA Hourly Continuation — LMWR/USDT P21_200

**Symbol:** LMWR/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.5080 |
| net_win_rate | 0.4281 |
| gross_profit_factor | 0.7556 |
| gross_win_rate | 0.4314 |
| sharpe_ratio | -5.0229 |
| sortino_ratio | -1.6623 |
| max_drawdown | 0.6917 |
| cagr | -0.5522 |
| net_avg_win | 52.5889 |
| net_avg_loss | -77.4987 |
| avg_hold_time_bars | 23.6993 |
| exposure | 0.6043 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
