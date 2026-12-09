# EMA Hourly Continuation — DAO/USDT P50_200

**Symbol:** DAO/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 327 |
| net_profit_factor | 0.2106 |
| net_win_rate | 0.3089 |
| gross_profit_factor | 0.3526 |
| gross_win_rate | 0.3150 |
| sharpe_ratio | -8.9200 |
| sortino_ratio | -3.0958 |
| max_drawdown | 0.8780 |
| cagr | -0.7825 |
| net_avg_win | 23.1422 |
| net_avg_loss | -49.1138 |
| avg_hold_time_bars | 13.9847 |
| exposure | 0.3811 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
