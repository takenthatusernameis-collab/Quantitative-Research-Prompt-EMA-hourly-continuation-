# EMA Hourly Continuation — SD/USDT P8_100

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.4371 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.6548 |
| gross_win_rate | 0.4089 |
| sharpe_ratio | -6.5841 |
| sortino_ratio | -2.6506 |
| max_drawdown | 0.8324 |
| cagr | -0.7159 |
| net_avg_win | 35.5513 |
| net_avg_loss | -54.2230 |
| avg_hold_time_bars | 15.3267 |
| exposure | 0.5701 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
