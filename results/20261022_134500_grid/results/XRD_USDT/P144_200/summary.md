# EMA Hourly Continuation — XRD/USDT P144_200

**Symbol:** XRD/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 185 |
| net_profit_factor | 0.4244 |
| net_win_rate | 0.4054 |
| gross_profit_factor | 0.7312 |
| gross_win_rate | 0.4324 |
| sharpe_ratio | -4.5384 |
| sortino_ratio | -1.1873 |
| max_drawdown | 0.5562 |
| cagr | -0.4294 |
| net_avg_win | 52.7350 |
| net_avg_loss | -84.7143 |
| avg_hold_time_bars | 7.0541 |
| exposure | 0.1087 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
