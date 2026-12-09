# EMA Hourly Continuation — LMWR/USDT P20_200

**Symbol:** LMWR/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.5112 |
| net_win_rate | 0.4309 |
| gross_profit_factor | 0.7583 |
| gross_win_rate | 0.4341 |
| sharpe_ratio | -4.9198 |
| sortino_ratio | -1.6352 |
| max_drawdown | 0.6894 |
| cagr | -0.5501 |
| net_avg_win | 51.9212 |
| net_avg_loss | -76.8886 |
| avg_hold_time_bars | 23.8714 |
| exposure | 0.6187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
