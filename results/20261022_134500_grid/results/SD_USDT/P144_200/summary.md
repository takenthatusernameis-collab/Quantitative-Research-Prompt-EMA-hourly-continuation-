# EMA Hourly Continuation — SD/USDT P144_200

**Symbol:** SD/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.4310 |
| net_win_rate | 0.4135 |
| gross_profit_factor | 0.8131 |
| gross_win_rate | 0.4346 |
| sharpe_ratio | -5.4195 |
| sortino_ratio | -1.5811 |
| max_drawdown | 0.6943 |
| cagr | -0.5399 |
| net_avg_win | 50.8325 |
| net_avg_loss | -83.1490 |
| avg_hold_time_bars | 6.9451 |
| exposure | 0.1361 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
