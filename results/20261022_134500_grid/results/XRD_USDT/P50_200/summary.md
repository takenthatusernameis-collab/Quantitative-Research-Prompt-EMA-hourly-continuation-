# EMA Hourly Continuation — XRD/USDT P50_200

**Symbol:** XRD/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 179 |
| net_profit_factor | 0.4983 |
| net_win_rate | 0.4134 |
| gross_profit_factor | 0.7075 |
| gross_win_rate | 0.4134 |
| sharpe_ratio | -3.7622 |
| sortino_ratio | -0.9482 |
| max_drawdown | 0.5048 |
| cagr | -0.3706 |
| net_avg_win | 63.0297 |
| net_avg_loss | -89.1428 |
| avg_hold_time_bars | 27.0223 |
| exposure | 0.4031 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
