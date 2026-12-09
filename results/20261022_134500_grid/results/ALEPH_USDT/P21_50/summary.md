# EMA Hourly Continuation — ALEPH/USDT P21_50

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 421 |
| net_profit_factor | 0.3047 |
| net_win_rate | 0.3753 |
| gross_profit_factor | 0.6009 |
| gross_win_rate | 0.4038 |
| sharpe_ratio | -9.0487 |
| sortino_ratio | -3.5327 |
| max_drawdown | 0.9170 |
| cagr | -0.8345 |
| net_avg_win | 25.3768 |
| net_avg_loss | -50.0334 |
| avg_hold_time_bars | 5.8171 |
| exposure | 0.2041 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
