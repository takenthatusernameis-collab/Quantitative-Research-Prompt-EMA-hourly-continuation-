# EMA Hourly Continuation — VERONA/USDT P8_26

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 626 |
| net_profit_factor | 0.4509 |
| net_win_rate | 0.4137 |
| gross_profit_factor | 0.8573 |
| gross_win_rate | 0.4441 |
| sharpe_ratio | -9.4694 |
| sortino_ratio | -4.5298 |
| max_drawdown | 0.9552 |
| cagr | -0.8925 |
| net_avg_win | 30.2077 |
| net_avg_loss | -47.2821 |
| avg_hold_time_bars | 4.9665 |
| exposure | 0.2591 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
