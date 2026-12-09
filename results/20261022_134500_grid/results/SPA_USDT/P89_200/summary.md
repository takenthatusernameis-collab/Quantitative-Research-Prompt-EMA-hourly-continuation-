# EMA Hourly Continuation — SPA/USDT P89_200

**Symbol:** SPA/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 269 |
| net_profit_factor | 0.3756 |
| net_win_rate | 0.4015 |
| gross_profit_factor | 0.6601 |
| gross_win_rate | 0.4089 |
| sharpe_ratio | -6.1305 |
| sortino_ratio | -1.9154 |
| max_drawdown | 0.7357 |
| cagr | -0.6090 |
| net_avg_win | 40.3117 |
| net_avg_loss | -71.9903 |
| avg_hold_time_bars | 13.1227 |
| exposure | 0.2942 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
