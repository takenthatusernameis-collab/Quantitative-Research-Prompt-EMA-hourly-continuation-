# EMA Hourly Continuation — XRD/USDT P8_100

**Symbol:** XRD/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.4886 |
| net_win_rate | 0.4231 |
| gross_profit_factor | 0.7386 |
| gross_win_rate | 0.4282 |
| sharpe_ratio | -5.5856 |
| sortino_ratio | -2.0794 |
| max_drawdown | 0.7606 |
| cagr | -0.6407 |
| net_avg_win | 43.6447 |
| net_avg_loss | -65.5121 |
| avg_hold_time_bars | 19.9026 |
| exposure | 0.6468 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
