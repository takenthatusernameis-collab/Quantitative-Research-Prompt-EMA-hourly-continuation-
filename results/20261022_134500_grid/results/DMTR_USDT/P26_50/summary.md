# EMA Hourly Continuation — DMTR/USDT P26_50

**Symbol:** DMTR/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.4481 |
| net_win_rate | 0.4541 |
| gross_profit_factor | 0.8922 |
| gross_win_rate | 0.4751 |
| sharpe_ratio | -6.2622 |
| sortino_ratio | -2.3325 |
| max_drawdown | 0.8043 |
| cagr | -0.6870 |
| net_avg_win | 37.3772 |
| net_avg_loss | -69.3727 |
| avg_hold_time_bars | 4.7612 |
| exposure | 0.1512 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
