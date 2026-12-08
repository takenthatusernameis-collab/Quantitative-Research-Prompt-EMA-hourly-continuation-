# EMA Hourly Continuation — QTUM/USDT P8_26

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 596 |
| net_profit_factor | 0.4255 |
| net_win_rate | 0.4111 |
| gross_profit_factor | 0.8795 |
| gross_win_rate | 0.4446 |
| sharpe_ratio | -9.7029 |
| sortino_ratio | -4.5417 |
| max_drawdown | 0.9545 |
| cagr | -0.8943 |
| net_avg_win | 28.8385 |
| net_avg_loss | -47.3075 |
| avg_hold_time_bars | 6.9161 |
| exposure | 0.3435 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
