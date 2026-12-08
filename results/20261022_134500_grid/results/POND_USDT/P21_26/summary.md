# EMA Hourly Continuation — POND/USDT P21_26

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.1832 |
| net_win_rate | 0.2990 |
| gross_profit_factor | 0.6889 |
| gross_win_rate | 0.3476 |
| sharpe_ratio | -16.5629 |
| sortino_ratio | -8.6056 |
| max_drawdown | 0.9981 |
| cagr | -0.9896 |
| net_avg_win | 10.7075 |
| net_avg_loss | -24.9362 |
| avg_hold_time_bars | 2.5823 |
| exposure | 0.1504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
