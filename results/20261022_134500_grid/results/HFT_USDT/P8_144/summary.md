# EMA Hourly Continuation — HFT/USDT P8_144

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 355 |
| net_profit_factor | 0.7504 |
| net_win_rate | 0.4986 |
| gross_profit_factor | 1.0398 |
| gross_win_rate | 0.5042 |
| sharpe_ratio | -2.3624 |
| sortino_ratio | -0.8536 |
| max_drawdown | 0.4471 |
| cagr | -0.3293 |
| net_avg_win | 72.0289 |
| net_avg_loss | -95.4447 |
| avg_hold_time_bars | 23.8958 |
| exposure | 0.7011 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
