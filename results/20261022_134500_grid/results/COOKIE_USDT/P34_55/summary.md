# EMA Hourly Continuation — COOKIE/USDT P34_55

**Symbol:** COOKIE/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.4349 |
| net_win_rate | 0.4433 |
| gross_profit_factor | 0.8730 |
| gross_win_rate | 0.4668 |
| sharpe_ratio | -7.4889 |
| sortino_ratio | -3.1082 |
| max_drawdown | 0.8771 |
| cagr | -0.7795 |
| net_avg_win | 32.4872 |
| net_avg_loss | -59.4784 |
| avg_hold_time_bars | 3.4433 |
| exposure | 0.1340 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
