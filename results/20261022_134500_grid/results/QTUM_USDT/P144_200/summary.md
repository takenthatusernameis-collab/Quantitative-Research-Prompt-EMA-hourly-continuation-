# EMA Hourly Continuation — QTUM/USDT P144_200

**Symbol:** QTUM/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.4393 |
| net_win_rate | 0.4607 |
| gross_profit_factor | 1.0297 |
| gross_win_rate | 0.4921 |
| sharpe_ratio | -4.6311 |
| sortino_ratio | -1.2283 |
| max_drawdown | 0.5868 |
| cagr | -0.4559 |
| net_avg_win | 50.3521 |
| net_avg_loss | -97.9288 |
| avg_hold_time_bars | 6.1728 |
| exposure | 0.0983 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
