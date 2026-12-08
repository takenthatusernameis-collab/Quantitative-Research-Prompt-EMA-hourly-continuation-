# EMA Hourly Continuation — DRIFT/USDT P12_21

**Symbol:** DRIFT/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 734 |
| net_profit_factor | 0.4186 |
| net_win_rate | 0.4278 |
| gross_profit_factor | 0.8632 |
| gross_win_rate | 0.4523 |
| sharpe_ratio | -10.6161 |
| sortino_ratio | -5.4963 |
| max_drawdown | 0.9790 |
| cagr | -0.9378 |
| net_avg_win | 22.4189 |
| net_avg_loss | -40.0395 |
| avg_hold_time_bars | 2.7057 |
| exposure | 0.1655 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
